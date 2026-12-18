"""Builds the OptimaVentures site two ways from parts/:
   index.html   one file preview, pages on # links (the shared artifact)
   launch/      one address per page for going live: /, /about/, /optima-crm/, /athleo/, /contact/
"""
import re, glob, os, json, shutil, html, hashlib

os.chdir(os.path.dirname(os.path.abspath(__file__)))  # run from anywhere
import sys as _sys
_sys.path.insert(0, os.path.join('..', 'legal'))
import legal as LG  # privacy, terms, account deletion and page not found, shared by the three sites
DOMAIN = 'https://optimaventures.ae'
# where the live site sends demo requests: our own server (server/server.js), which holds the Optima CRM details
LEAD_URL = '/api/lead'
TODAY = '2026-12-14'

PAGES = {
    'home': dict(path='', part='10_home', name='Home',
        t='OptimaVentures | Real Estate CRM and Academy Software, Dubai',
        d='OptimaVentures makes Optima CRM for real estate companies and Athleo for sports academies, and sets up and supports both from Dubai Silicon Oasis.'),
    'about': dict(path='about/', part='20_about', name='About',
        t='About OptimaVentures | Software Solutions Company in Dubai',
        d='OptimaVentures is a software solutions company in Dubai Silicon Oasis and part of the Optima group, with OptimaSys in Marbella and OptimaGeeks in Lahore.'),
    'optima-crm': dict(path='optima-crm/', part='30_crm', name='Optima CRM',
        t='Real Estate CRM in Dubai, the UAE and GCC | Optima CRM',
        d='Real estate CRM for brokerages, property managers and developers: portal and Facebook leads, listings, tenancies, Ejari, cheques and off plan sales.'),
    'athleo': dict(path='athleo/', part='40_athleo', name='Athleo',
        t='Athleo | Sports Academy Management Software in the UAE',
        d='Athleo is the sports academy app for the UAE: enrollment, monthly fees, schedules, attendance, player progress, tournaments and court booking in one place.'),
    'contact': dict(path='contact/', part='50_contact', name='Contact',
        t='Book a Demo | OptimaVentures, Dubai Silicon Oasis',
        d='Book a demo of Optima CRM or Athleo with our team in Dubai Silicon Oasis. Message +971 50 875 0960 on WhatsApp or email info@optimaventures.ae.'),
    'privacy-policy': dict(path='privacy-policy/', part='45_privacy', name='Privacy Policy', og='home', doc=LG.company_privacy,
        t='Privacy Policy | OptimaVentures',
        d='How OptimaVentures uses the details you share through optimaventures.ae, by email or on WhatsApp. No cookies, no tracking, and we never sell your data.'),
    'terms': dict(path='terms/', part='46_terms', name='Terms and Conditions', og='home', doc=LG.company_terms,
        t='Terms and Conditions | OptimaVentures',
        d='The terms for using optimaventures.ae, the website of OptimaVentures in Dubai Silicon Oasis. Optima CRM and Athleo have their own terms.'),
}
for k, p in PAGES.items():
    assert len(p['t']) <= 60 and len(p['d']) <= 158, (k, len(p['t']), len(p['d']))

# ---------- parts ----------
parts = {os.path.basename(p)[:-5]: open(p).read() for p in sorted(glob.glob('parts/*.html'))}
for _k, _p in PAGES.items():
    if _p.get('doc'):
        parts[_p['part']] = '<!-- ================= %s ================= -->\n<div class="view" data-view="%s" id="%s-page" hidden>\n%s\n</div>\n' % (_k.upper(), _k, _k, LG.render(_p['doc'](), 'mk'))
_first = min(p['part'] for p in PAGES.values() if p.get('doc'))
parts[_first] = '<style>\n:root{--lg-a:var(--blue);--lg-t:var(--tint)}\n%s\n</style>\n' % LG.CSS + parts[_first]
good = open('parts/wa-symbol.svg').read().strip()  # the WhatsApp icon, kept in one place
tpl = open('parts/form.tpl').read()

def fix(s):
    s = re.sub(r'<symbol id="i-wa"[^>]*>.*?</symbol>', lambda m: good, s, flags=re.S)
    s = s.replace('By card in the app, or by uploading a transfer slip that you approve.', 'By card in the app, or by uploading a transfer slip.')
    for k in ['c', 'd']:
        s = s.replace('{{FORM:%s}}' % k, tpl.replace('{p}', 'f' + k))
    return s

CLIENTS = json.load(open('logos/sizes.json'))
ORDER = ['anqa', 'beacon', 'alsayab', 'ennova', 'smartcube', 'silverkey', 'alfalah']
CLIENTS_HTML = '<ul class="logos" aria-label="Clients">' + ''.join(
    '<li><img src="assets/clients/%s.png" alt="%s" width="%d" height="%d" loading="lazy"></li>' % (k, CLIENTS[k]['name'], CLIENTS[k]['dw'], CLIENTS[k]['dh']) for k in ORDER) + '</ul>'
# client quotes: only add a quote here once the client has approved the wording, name and role
TQ = json.load(open(os.environ.get('TQ_FILE', 'testimonials.json')))
def tq_card(t):
    c = CLIENTS.get(t.get('client'), {})
    logo = '<img src="assets/clients/%s.png" alt="" width="%d" height="%d" loading="lazy">' % (t['client'], c['dw'], c['dh']) if c else ''
    av = '<span class="tq-av" aria-hidden="true">%s</span>' % html.escape(t['name'][:1].upper()) if not t.get('ph') else ''
    return ('<li class="tq up rv"><figure><blockquote><p>%s</p></blockquote><figcaption>%s<span><b>%s</b><small>%s</small></span>%s</figcaption></figure></li>'
            % (html.escape(t['quote']), av, html.escape(t['name']), html.escape(t['role']), logo)).replace('class="tq up rv"', 'class="tq%s up rv"' % (' ph' if t.get('ph') else ''))
if TQ:
    TQ_HTML = ('<div class="tq-wrap" data-tq><div class="tq-top"><p class="mk">In their words</p><div class="tq-nav"><button type="button" aria-label="Previous"></button><button type="button" aria-label="Next"></button></div></div>'
               '<ul class="tq-row%s">' % (' n%d' % len(TQ) if len(TQ) < 3 else '') + ''.join(tq_card(t) for t in TQ) + '</ul></div>')
else:
    TQ_HTML = ('<div class="tq-wrap pv"><p class="pv-note">Preview only: approved client quotes appear here, with name, role and company</p>'
               '<ul class="tq-row"><li class="tq ph"><figure><blockquote><p>A short quote in the client\'s own words, approved by them.</p></blockquote>'
               '<figcaption><span><b>Name</b><small>Role, Company</small></span></figcaption></figure></li></ul></div>')
parts = {k: fix(v).replace('{{CLIENTS}}', CLIENTS_HTML).replace('{{TESTIMONIALS}}', TQ_HTML) for k, v in parts.items()}
META = {k: {'t': p['t'], 'd': p['d']} for k, p in PAGES.items()}
parts['90_js'] = parts['90_js'].replace('{{META}}', json.dumps(META, ensure_ascii=False))

head = parts['00_head']
head = head.replace('<title>OptimaVentures</title>', '<title>%s</title>' % html.escape(PAGES['home']['t']))
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(PAGES['home']['d']), head)
ICONS = '<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">\n'
head = head.replace('<meta name="theme-color" content="#ffffff">\n', '<meta name="theme-color" content="#ffffff">\n' + ICONS)
parts['00_head'] = head

# ---------- checks on the words ----------
def prose(s):
    s = re.sub(r'<(style|script)[^>]*>.*?</\1>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return html.unescape(s)
allp = prose(''.join(parts.values()))
for bad in ['—', '–', ' - ']:
    if bad in allp: print('check connector:', repr(bad), allp[allp.index(bad) - 60: allp.index(bad) + 60])
for word in ['Arabic', 'Sales CRM', 'our own engineers', 'partner',
             'seamless', 'cutting-edge', 'leverage', 'empower', 'robust', 'revolutionize', 'streamline', 'game changer', 'world-class']:
    for m in re.finditer(re.escape(word), allp, re.I):
        print('check word:', word, '|', allp[max(0, m.start() - 50): m.end() + 50].replace('\n', ' '))

# ---------- 1. the one file preview ----------
spa = ''.join(parts[k] for k in sorted(parts)).replace('{{LEAD_URL}}', '')  # the preview never sends leads
os.makedirs('../preview', exist_ok=True)
open('../preview/index.html', 'w').write(spa)
print('preview:', len(spa) // 1024, 'KB')

# ---------- 2. the launch folder ----------
OUT = '../dist'
if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/assets')

contact_view, tail = parts['50_contact'].split('</main>', 1)
tail = '</main>' + tail
view_html = {k: (contact_view if k == 'contact' else parts[p['part']]) for k, p in PAGES.items()}
id_view = {}
for k, v in view_html.items():
    for m in re.finditer(r'\sid="([^"]+)"', v): id_view.setdefault(m.group(1), k)

styles = []
def take_styles(s):
    def grab(m):
        styles.append(m.group(1)); return ''
    return re.sub(r'<style>(.*?)</style>\n?', grab, s, flags=re.S)
# collect every style block once, in document order, for one shared stylesheet
for k in sorted(parts):
    if k == '90_js': continue
    take_styles(parts[k])
css = '\n'.join(s.strip('\n') for s in styles)
css = css.replace('url(assets/', 'url(')
open(OUT + '/assets/site.css', 'w').write(css)
js = re.search(r'<script>\n(.*)</script>', parts['90_js'], re.S).group(1).replace('{{LEAD_URL}}', LEAD_URL)
open(OUT + '/assets/site.js', 'w').write(js)
# a fingerprint of each file in its link, so browsers and Cloudflare fetch the new one after every change
VER = {k: hashlib.sha1(v.encode()).hexdigest()[:10] for k, v in (('css', css), ('js', js))}

ORG = {
    '@type': 'Organization', '@id': DOMAIN + '/#org', 'name': 'OptimaVentures', 'legalName': 'OptimaVentures Consultancy FZCO',
    'url': DOMAIN + '/', 'logo': DOMAIN + '/assets/ov-logo.png', 'email': 'info@optimaventures.ae', 'telephone': '+971508750960',
    'description': 'A software solutions company in Dubai Silicon Oasis, part of the Optima group, making Optima CRM for real estate companies and Athleo for sports academies.',
    'address': {'@type': 'PostalAddress', 'streetAddress': 'Dubai Silicon Oasis', 'addressLocality': 'Dubai', 'addressCountry': 'AE'},
    'areaServed': ['AE', 'SA', 'QA', 'KW', 'BH', 'OM'],
    'contactPoint': {'@type': 'ContactPoint', 'telephone': '+971508750960', 'email': 'info@optimaventures.ae', 'contactType': 'sales', 'areaServed': ['AE', 'SA', 'QA', 'KW', 'BH', 'OM'], 'availableLanguage': 'English'},
}
SITE = {'@type': 'WebSite', '@id': DOMAIN + '/#website', 'url': DOMAIN + '/', 'name': 'OptimaVentures', 'publisher': {'@id': DOMAIN + '/#org'}, 'inLanguage': 'en'}
APPS = {
    'optima-crm': {'@type': 'SoftwareApplication', 'name': 'Optima CRM', 'applicationCategory': 'BusinessApplication', 'applicationSubCategory': 'Real estate CRM',
        'operatingSystem': 'Web, iOS, Android', 'url': DOMAIN + '/optima-crm/', 'sameAs': ['https://me.optima-crm.com'], 'provider': {'@id': DOMAIN + '/#org'},
        'description': 'Real estate CRM for brokerages, property managers and developers in the UAE and the GCC.',
        'featureList': ['Lead management with Bayut, Property Finder, Dubizzle, Facebook and Instagram lead ads, WhatsApp and website leads', 'Automatic lead assignment by rotation, performance or area',
                        'Follow up reminders and contact rate by agent', 'Account pipeline from lead to client', 'Listings published to portals',
                        'Deal pipeline, digital sales offers, invoicing and commission tracking', 'Tenancy contracts with approvals, Ejari, post dated cheques, rent collection and renewals', 'Maintenance and cleaning tickets',
                        'Off plan unit inventory, sales offers, reservations, SPA and Oqood, payment plans and broker commissions', 'Dashboards for sales, rentals and operations', 'Mobile app for agents on iPhone and Android']},
    'athleo': {'@type': 'SoftwareApplication', 'name': 'Athleo', 'applicationCategory': 'BusinessApplication', 'applicationSubCategory': 'Sports academy management',
        'operatingSystem': 'Web, iOS, Android', 'url': DOMAIN + '/athleo/', 'sameAs': ['https://goathleo.com'], 'provider': {'@id': DOMAIN + '/#org'},
        'description': 'Sports academy management software and app for academies in the UAE.',
        'featureList': ['Enrollment requests', 'Monthly fees with reminders, paid by card or transfer slip', 'Sibling discounts', 'Session calendar by group, venue and court',
                        'Broadcasts to families for cancellations, venue changes and safety alerts', 'Attendance marked by coaches, with streaks', 'Development reviews and player stats',
                        'Tournaments with categories, rosters, consent, fees, fixtures and results', 'Online court booking with card payment', 'Branches, revenue overview and audit log', 'Apps for owners, coaches, parents and players']},
}

def text(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()

def page_url(k): return DOMAIN + '/' + PAGES[k]['path']

def ld(k, body):
    g = [ORG, SITE]
    crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': DOMAIN + '/'}]
    if k != 'home': crumbs.append({'@type': 'ListItem', 'position': 2, 'name': PAGES[k]['name'], 'item': page_url(k)})
    g.append({'@type': 'WebPage', '@id': page_url(k) + '#page', 'url': page_url(k), 'name': PAGES[k]['t'], 'description': PAGES[k]['d'],
              'isPartOf': {'@id': DOMAIN + '/#website'}, 'about': {'@id': DOMAIN + '/#org'}, 'inLanguage': 'en',
              'primaryImageOfPage': DOMAIN + '/assets/og/%s.jpg' % PAGES[k].get('og', k),
              'breadcrumb': {'@type': 'BreadcrumbList', 'itemListElement': crumbs}})
    if k in APPS: g.append(APPS[k])
    qa = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', body, re.S)
    if qa:
        g.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': text(q), 'acceptedAnswer': {'@type': 'Answer', 'text': text(a)}} for q, a in qa]})
    return '<script type="application/ld+json">%s</script>' % json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

def links(s, k, root):
    def href(m):
        x = m.group(1)
        if x == 'home': return 'href="%s"' % (root or './')
        if x == 'contact': return 'href="%scontact/" data-demo' % root
        if x in PAGES: return 'href="%s%s"' % (root, PAGES[x]['path'])
        w = id_view.get(x)
        if w and w != k: return 'href="%s%s#%s"' % (root, PAGES[w]['path'], x)
        return m.group(0)
    s = re.sub(r'href="#([^"]+)"', href, s)
    s = s.replace('src="assets/', 'src="%sassets/' % root).replace('href="assets/', 'href="%sassets/' % root)
    s = s.replace('data-video="videos/', 'data-video="%svideos/' % root)
    return s

pages_written = []
for k, p in PAGES.items():
    root = '' if k == 'home' else '../'
    h = take_styles(parts['00_head'])
    styles.clear()
    h = re.sub(r'<meta name="claude:search"[^>]*>\n', '', h)
    h = h.replace('<title>%s</title>' % html.escape(PAGES['home']['t']), '<title>%s</title>' % html.escape(p['t']))
    h = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(p['d']), h)
    url, img = page_url(k), DOMAIN + '/assets/og/%s.jpg' % p.get('og', k)
    extra = (
        '<link rel="canonical" href="%s">\n' % url +
        '<meta property="og:type" content="website">\n<meta property="og:site_name" content="OptimaVentures">\n<meta property="og:locale" content="en_AE">\n' +
        '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n' % (html.escape(p['t']), html.escape(p['d'])) +
        '<meta property="og:url" content="%s">\n<meta property="og:image" content="%s">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n' % (url, img) +
        '<meta name="twitter:card" content="summary_large_image">\n' +
        '<link rel="preload" href="%sassets/fonts/archivo-black.woff" as="font" type="font/woff" crossorigin>\n' % root +
        '<link rel="stylesheet" href="%sassets/site.css?v=%s">\n' % (root, VER['css']))
    h = h.replace('<script>document.documentElement', extra + '<script>document.documentElement')
    h = h.replace('</head>', ld(k, view_html[k]) + '\n</head>')
    h = h.replace('<body>', '<body data-page="%s">' % k)
    # the current page is marked in both menus
    h = re.sub(r'(<a )(href="#%s">)' % re.escape(k), r'\1aria-current="page" \2', h)
    v = take_styles(view_html[k])
    styles.clear()
    v = re.sub(r'(<div class="view" data-view="[^"]+" id="[^"]+")\s+hidden>', r'\1>', v)
    t = take_styles(tail); styles.clear()
    doc = h + v + t + '<script src="%sassets/site.js?v=%s"></script>\n</body>\n</html>\n' % (root, VER['js'])
    doc = links(doc, k, root)
    d = OUT + '/' + p['path']
    os.makedirs(d, exist_ok=True)
    open(d + 'index.html', 'w').write(doc)
    pages_written.append(d + 'index.html')

# page not found: served by our server, with status 404, for any address that does not exist
h = take_styles(parts['00_head']); styles.clear()
h = re.sub(r'<meta name="claude:search"[^>]*>\n', '', h)
h = h.replace('<title>%s</title>' % html.escape(PAGES['home']['t']), '<title>Page not found | OptimaVentures</title>')
h = h.replace('<script>document.documentElement', '<meta name="robots" content="noindex">\n<link rel="stylesheet" href="/assets/site.css?v=%s">\n' % VER['css'] + '<script>document.documentElement')
h = h.replace('<body>', '<body data-page="404">')
t = take_styles(tail); styles.clear()
nf_view = '<div class="view" data-view="404" id="nf-page">\n%s\n</div>\n' % LG.render(LG.not_found([('Home', '#home'), ('Optima CRM', '#optima-crm'), ('Athleo', '#athleo'), ('About us', '#about'), ('Contact', '#contact'), ('Privacy Policy', '#privacy-policy')]), 'mk')
open(OUT + '/404.html', 'w').write(links(h + nf_view + t + '<script src="/assets/site.js?v=%s"></script>\n</body>\n</html>\n' % VER['js'], '404', '/'))

# sitemap, robots
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
# sitemap dates: a page's date moves only when the page itself changes. src/lastmod.json keeps each page's
# fingerprint and date; commit it with the site. The ?v= asset numbers are left out of the fingerprint.
def page_dates(keys, file_of):
    import hashlib, datetime
    rec_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lastmod.json')
    rec = json.load(open(rec_file)) if os.path.exists(rec_file) else {}
    today = datetime.date.today().isoformat()
    out = {}
    for k in keys:
        fp = hashlib.sha256(re.sub(r'\?v=[0-9a-f]+', '', open(file_of(k)).read()).encode()).hexdigest()[:16]
        old = rec.get(k) or {}
        out[k] = old['date'] if old.get('hash') == fp else today
        rec[k] = {'hash': fp, 'date': out[k]}
    with open(rec_file, 'w') as f: json.dump(rec, f, indent=1, sort_keys=True); f.write('\n')
    return out

DATES = page_dates(list(PAGES), lambda k: OUT + '/' + PAGES[k]['path'] + 'index.html')
for k in PAGES:
    sm += '  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % (page_url(k), DATES[k])
sm += '</urlset>\n'
open(OUT + '/sitemap.xml', 'w').write(sm)
open(OUT + '/robots.txt', 'w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % DOMAIN)

# files that must sit at the site's root exactly as they are, such as the Google Search Console or Bing verification file: put them in src/root/
_root = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'root')
if os.path.isdir(_root):
    for _f in os.listdir(_root):
        if os.path.isfile(os.path.join(_root, _f)) and not _f.startswith(('.', 'README')): shutil.copy(os.path.join(_root, _f), os.path.join(OUT, _f))

# copy only the assets the site uses
used = set()
for f in pages_written + [OUT + '/assets/site.css']:
    s = open(f).read()
    used |= set(re.findall(r'assets/([A-Za-z0-9_./-]+\.(?:png|jpg|webp|svg|woff2?))', s))
    used |= set(re.findall(r'url\((fonts/[^)]+)\)', s))
    used |= set(re.findall(r'url\(([A-Za-z0-9_-]+\.(?:png|jpg|webp|svg))\)', s))
for u in sorted(used):
    src = 'assets/' + u
    if os.path.exists(src):
        os.makedirs(os.path.dirname(OUT + '/assets/' + u), exist_ok=True)
        shutil.copy(src, OUT + '/assets/' + u)
    elif not u.startswith('og/'):
        print('missing asset:', u)
print('launch:', len(pages_written), 'pages,', len(used), 'assets')
