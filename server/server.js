/*
  Website server for optimaventures.ae, the Optima CRM site and the Athleo site.
  The same file is in each project's server/ folder (optimaventures_v2, optima-crm-website, athleo-website):
  when you change one, copy it to the other two.

  - POST /api/lead takes a demo request from the website's forms and sends it to Optima CRM as a Quick Lead.
    The Optima CRM user ID is read from the environment (or server/.env) and never reaches the browser.
  - Any other GET serves the built site from ../dist, so this one process can run the whole website.
    Nginx (or Apache) sits in front for the domain and HTTPS and passes requests here (see nginx.conf.example).

  No packages to install. Needs Node 18 or newer (built in fetch).
  On the server it runs in Docker: docker compose up -d --build  (see docker-compose.yml)
  For a quick look on your own computer: node server/server.js
*/
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');

/* settings: from server/.env if it exists, then from the environment */
const envFile = path.join(__dirname, '.env');
if (fs.existsSync(envFile)) {
  for (const line of fs.readFileSync(envFile, 'utf8').split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z_][A-Z0-9_]*)\s*=\s*(.*?)\s*$/);
    if (m && !(m[1] in process.env)) process.env[m[1]] = m[2].replace(/^["']|["']$/g, '');
  }
}
const PORT = Number(process.env.PORT || 3107);
const HOST = process.env.HOST || '127.0.0.1';
/* testing: leads go to the staging CRM. For launch set CRM_URL=https://app.optima-crm.io/v3/accounts/quick-lead in server/.env */
const CRM_URL = process.env.CRM_URL || 'https://stage.optima-crm.io/v3/accounts/quick-lead';
const CRM_USER = process.env.CRM_USER || '';
/* each site's docker-compose.yml sets SITE_DIR, CRM_SOURCE and ALLOWED_ORIGINS for its own pages; these are the company site's defaults */
const CRM_SOURCE = process.env.CRM_SOURCE || 'ov-website';
const ALLOWED_ORIGINS = (process.env.ALLOWED_ORIGINS || 'https://optimaventures.ae,https://www.optimaventures.ae')
  .split(',').map(s => s.trim()).filter(Boolean);
const ROOT = path.resolve(__dirname, '..', process.env.SITE_DIR || 'dist');

if (!CRM_USER) console.warn('CRM_USER is not set: demo requests will be refused until it is.');

/* a few requests per visitor are plenty; this keeps scripts from flooding the CRM */
const RATE_MAX = 5, RATE_WINDOW = 10 * 60 * 1000;
const hits = new Map();
const tooMany = ip => {
  const now = Date.now(), list = (hits.get(ip) || []).filter(t => now - t < RATE_WINDOW);
  list.push(now); hits.set(ip, list);
  if (hits.size > 5000) for (const [k, v] of hits) if (!v.some(t => now - t < RATE_WINDOW)) hits.delete(k);
  return list.length > RATE_MAX;
};

const clean = (v, max = 300) => String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]+/g, ' ').trim().slice(0, max);
const cleanText = (v, max = 2000) => String(v == null ? '' : v).replace(/[\u0000-\u0009\u000b-\u001f\u007f]+/g, ' ').trim().slice(0, max);

/* phone as digits with the country code, the way Optima CRM expects it (971501234567) */
const mobileOf = d => {
  const n = clean(d.phone, 40).replace(/\D/g, '');
  if (!n) return '';
  const cc = clean(d.country_code, 8);
  if (cc && cc !== 'other') return cc.replace(/\D/g, '') + n.replace(/^0+/, '');
  return n.replace(/^00/, '');
};

/* the form's answers in the shape of an Optima CRM Quick Lead */
const toLead = d => {
  const full = clean(d.name, 120).replace(/\s+/g, ' ');
  const bits = full.split(' ');
  const lead = { full_name: full, forename: bits[0], source: CRM_SOURCE };
  if (bits.length > 1) lead.surname = bits.slice(1).join(' ');
  const email = clean(d.email, 200);
  if (email) lead.email = email;
  const m = mobileOf(d);
  if (m) lead.mobile = m.length <= 15 ? Number(m) : m;
  const interest = clean(d.interest, 60), module = clean(d.module, 60);
  const company = clean(d.company, 160), msg = cleanText(d.message);
  const lines = [];
  const meta = { source: CRM_SOURCE, form: clean(d.form, 40), interest, module, page: clean(d.page, 200) };
  if (interest === 'Optima CRM') {
    /* the same five questions as our Facebook lead forms, so website leads are scored the same way */
    const platform = clean(d.platform, 40) || 'general';
    const business = clean(d.q1, 80), size = clean(d.q2, 40), sizeQ = clean(d.size_q, 60), role = clean(d.role, 40), start = clean(d.start, 40);
    lines.push('Demo of Optima CRM' + (module ? ' (' + module + ')' : ''));
    if (business) lines.push(clean(d.business_q, 60).replace(/\?$/, '') + ': ' + business);
    if (size) lines.push((sizeQ || 'Size').replace(/\?$/, '') + ': ' + size);
    if (role) lines.push('Role: ' + role);
    if (start) lines.push('Start: ' + start);
    if (company) lines.push('Company: ' + company);
    Object.assign(meta, { lead_form: platform, business, size_question: sizeQ, size, role, start, company });
  } else {
    lines.push(interest === 'General enquiry' ? 'General enquiry' : 'Demo of ' + (interest || 'our solutions') + (module ? ' (' + module + ')' : ''));
    const teamSize = clean(d.team_size, 40), loc = clean(d.location, 60);
    if (company) lines.push('Company: ' + company);
    if (teamSize) lines.push('Team size: ' + teamSize);
    if (loc) lines.push('Location: ' + loc);
    Object.assign(meta, { company, team_size: teamSize, location: loc });
  }
  if (msg) lines.push('Message: ' + msg);
  lead.message = lines.join('\n');
  lead.e_meta = Object.fromEntries(Object.entries(meta).filter(([, v]) => v));
  return lead;
};

const json = (res, code, body, extra = {}) => {
  res.writeHead(code, Object.assign({ 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' }, extra));
  res.end(JSON.stringify(body));
};

const readBody = req => new Promise((ok, bad) => {
  let size = 0; const chunks = [];
  req.on('data', c => { size += c.length; if (size > 32 * 1024) { bad(new Error('too large')); req.destroy(); } else chunks.push(c); });
  req.on('end', () => ok(Buffer.concat(chunks).toString('utf8')));
  req.on('error', bad);
});

const handleLead = async (req, res) => {
  const origin = req.headers.origin;
  if (origin && !ALLOWED_ORIGINS.includes(origin)) return json(res, 403, { ok: false });
  const ip = clean(String(req.headers['x-forwarded-for'] || '').split(',')[0] || req.socket.remoteAddress, 60);
  if (tooMany(ip)) return json(res, 429, { ok: false });
  let d;
  try { d = JSON.parse(await readBody(req)); } catch (e) { return json(res, 400, { ok: false }); }
  if (!d || typeof d !== 'object') return json(res, 400, { ok: false });
  /* the hidden "website" field is a trap for bots: say thank you and send nothing */
  if (clean(d.website)) return json(res, 200, { ok: true });
  const lead = toLead(d);
  if (!lead.full_name || (!lead.email && !lead.mobile)) return json(res, 400, { ok: false });
  if (lead.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(lead.email)) return json(res, 400, { ok: false });
  if (!CRM_USER) return json(res, 503, { ok: false });
  try {
    const r = await fetch(CRM_URL + '?user=' + encodeURIComponent(CRM_USER), {
      method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(lead), signal: AbortSignal.timeout(15000),
    });
    const text = await r.text();
    let j = null; try { j = JSON.parse(text); } catch (e) {}
    if (!r.ok || (j && (j.success === false || j.status === 'error' || j.error))) {
      console.error(new Date().toISOString(), 'Optima CRM refused the lead:', r.status, text.slice(0, 300));
      return json(res, 502, { ok: false });
    }
    return json(res, 200, { ok: true });
  } catch (e) {
    console.error(new Date().toISOString(), 'Optima CRM could not be reached:', e.message);
    return json(res, 502, { ok: false });
  }
};

/* the built site, for when this process serves the whole website */
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.ico': 'image/x-icon',
  '.woff': 'font/woff', '.woff2': 'font/woff2', '.xml': 'application/xml', '.txt': 'text/plain; charset=utf-8', '.mp4': 'video/mp4' };
// text files are sent compressed (gzip) when the browser accepts it: smaller pages load faster, which search engines reward
const ZIP = new Set(['.html', '.css', '.js', '.json', '.svg', '.xml', '.txt']);
const zipped = new Map();   // compressed copies, kept in memory until the file changes
const gzipOf = (f, mtime) => {
  const key = f + ':' + mtime;
  if (!zipped.has(key)) zipped.set(key, zlib.gzipSync(fs.readFileSync(f), { level: 9 }));
  return zipped.get(key);
};
// addresses of the old me.optima-crm.com site that search engines know: each moves to the nearest new page
const OLD = { '/en': '/', '/en/about': '/', '/en/faq': '/', '/en/real-estate-software': '/',
  '/en/privacy': '/privacy-policy/', '/en/terms': '/terms/', '/en/terms.html': '/terms/' };
const serveFile = (req, res) => {
  // one address per site: www.example.com moves to example.com, so search engines see one site, not two
  const host = String(req.headers.host || '').toLowerCase();
  if (host.startsWith('www.') && ALLOWED_ORIGINS.includes('https://' + host.slice(4))) { res.writeHead(301, { Location: 'https://' + host.slice(4) + req.url }); return res.end(); }
  let p;
  try { p = decodeURIComponent(new URL(req.url, 'http://x').pathname); } catch (e) { res.writeHead(400); return res.end(); }
  let f = path.normalize(path.join(ROOT, p));
  if (!f.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
  let moved = OLD[p.length > 1 ? p.replace(/\/$/, '') : p];
  if (!moved && p.startsWith('/en/') && !fs.existsSync(f)) moved = '/';
  if (moved && fs.existsSync(path.join(ROOT, moved, 'index.html'))) { res.writeHead(301, { Location: moved }); return res.end(); }
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) {
    if (!p.endsWith('/')) { res.writeHead(301, { Location: p + '/' }); return res.end(); }
    f = path.join(f, 'index.html');
  }
  if (!fs.existsSync(f)) {
    // our own page not found, with links back into the site; plain text if the build has none
    const nf = path.join(ROOT, '404.html');
    if (fs.existsSync(nf) && req.method !== 'HEAD') { res.writeHead(404, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-cache' }); return fs.createReadStream(nf).pipe(res); }
    res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' }); return res.end('Not found');
  }
  const ext = path.extname(f).toLowerCase(), st = fs.statSync(f), size = st.size;
  const head = { 'Content-Type': TYPES[ext] || 'application/octet-stream', 'Cache-Control': ext === '.html' ? 'no-cache' : 'public, max-age=604800', 'Accept-Ranges': 'bytes' };
  if (ZIP.has(ext)) {
    head.Vary = 'Accept-Encoding';
    if (/\bgzip\b/.test(req.headers['accept-encoding'] || '') && !req.headers.range) {
      const body = gzipOf(f, st.mtimeMs);
      res.writeHead(200, { ...head, 'Content-Encoding': 'gzip', 'Content-Length': body.length });
      return res.end(req.method === 'HEAD' ? undefined : body);
    }
  }
  // part of a file on request: iPhones only play a video when the server can send it in parts
  const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.range || '');
  if (m && (m[1] || m[2])) {
    let start = m[1] ? Number(m[1]) : Math.max(0, size - Number(m[2]));
    let end = m[1] && m[2] ? Math.min(Number(m[2]), size - 1) : size - 1;
    if (start > end || start >= size) { res.writeHead(416, { 'Content-Range': `bytes */${size}` }); return res.end(); }
    res.writeHead(206, { ...head, 'Content-Range': `bytes ${start}-${end}/${size}`, 'Content-Length': end - start + 1 });
    if (req.method === 'HEAD') return res.end();
    return fs.createReadStream(f, { start, end }).pipe(res);
  }
  res.writeHead(200, { ...head, 'Content-Length': size });
  if (req.method === 'HEAD') return res.end();
  fs.createReadStream(f).pipe(res);
};

const server = http.createServer((req, res) => {
  const url = req.url.split('?')[0];
  if (url === '/api/lead') {
    if (req.method === 'POST') return handleLead(req, res);
    return json(res, 405, { ok: false }, { Allow: 'POST' });
  }
  if (req.method === 'GET' || req.method === 'HEAD') return serveFile(req, res);
  res.writeHead(405); res.end();
});
server.on('error', e => {
  if (e.code === 'EADDRINUSE') console.error(`Port ${PORT} is already used by another program. Set a free PORT in server/.env and start again.`);
  else console.error(e.message);
  process.exit(1);
});
server.listen(PORT, HOST, () => console.log(`OptimaVentures website on http://${HOST}:${PORT}, sending leads to ${new URL(CRM_URL).host}`));
