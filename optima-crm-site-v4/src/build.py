"""Builds the Optima CRM product site, V4 (the building, messy desks and people stories), two ways from parts/:
   ../preview/index.html   one file preview, pages on # links (the shared artifact)
   ../dist/                one address per page for going live: /, /lead-management/, /brokerage-platform/,
                           /property-management/, /developer-platform/, /mobile-apps/, /book-a-demo/
The page parts come from tools/make_parts.py: words and screens from the company site, drawings from tools/skyline.py.
"""
import re, glob, os, json, shutil, html, hashlib

os.chdir(os.path.dirname(os.path.abspath(__file__)))  # run from anywhere
import sys as _sys
_sys.path.insert(0, os.path.join('..', '..', 'legal'))
import legal as LG  # privacy, terms, account deletion and page not found, shared by the three sites
# the address the site goes live on (to confirm before launch)
DOMAIN = os.environ.get('SITE_DOMAIN', 'https://me.optima-crm.com')
COMPANY = 'https://optimaventures.ae'
# where the live site sends demo requests: our own server (server/server.js), which holds the Optima CRM details
LEAD_URL = '/api/lead'
TODAY = '2026-12-17'

PAGES = {
    'home': dict(path='', part='10_home', name='Home',
        t='Optima CRM | Real Estate CRM for the UAE and the GCC',
        d='Real estate CRM with an AI assistant built in. Just ask, and Optima CRM does the work. Built for brokers, property managers and developers in the UAE.'),
    'lead-management': dict(path='lead-management/', part='20_lead', name='Lead Management',
        t='Real Estate Lead Management in the UAE | Optima CRM',
        d='Leads from Bayut, Property Finder, Dubizzle, Facebook and Instagram ads, WhatsApp and your website, assigned to an agent the moment they arrive.'),
    'brokerage-platform': dict(path='brokerage-platform/', part='30_brokerage', name='Brokerage Platform',
        t='CRM for Real Estate Brokerages in the UAE | Optima CRM',
        d='List once, publish to Bayut, Property Finder and Dubizzle, send sales offers and follow every deal through to commission.'),
    'property-management': dict(path='property-management/', part='40_property', name='Property Management',
        t='Property Management Software in the UAE | Optima CRM',
        d='Tenancy contracts, Ejari, post dated cheques, rent collection, renewals and maintenance for every unit, with apps for owners and tenants.'),
    'developer-platform': dict(path='developer-platform/', part='50_developer', name='Developer Platform',
        t='Off Plan Sales Software for UAE Developers | Optima CRM',
        d='Live unit inventory, sales offers, reservations, SPA and Oqood, payment plans and broker commissions, so your team and your brokers see the same picture.'),
    'mobile-apps': dict(path='mobile-apps/', part='60_apps', name='Mobile apps',
        t='Optima CRM Apps for Agents, Owners and Tenants',
        d='The Optima CRM app for agents on iPhone and Android, an owner app for payouts and statements, and a tenant app for cheques, payments and repairs.'),
    'contact': dict(path='book-a-demo/', part='70_contact', name='Book a demo',
        t='Book a Demo of Optima CRM | Pricing in AED',
        d='Book a demo of Optima CRM with our team in Dubai Silicon Oasis and get a quote in AED for the parts you use. WhatsApp +971 50 875 0960.'),
    'privacy-policy': dict(path='privacy-policy/', part='65_privacy', name='Privacy Policy', og='home', doc=LG.crm_privacy,
        t='Privacy Policy | Optima CRM',
        d='How Optima CRM collects, uses and protects information on this website, in the web app and in the apps for agents, owners and tenants.'),
    'terms': dict(path='terms/', part='66_terms', name='Terms and Conditions', og='home', doc=LG.crm_terms,
        t='Terms and Conditions | Optima CRM',
        d='The terms for using Optima CRM, the real estate CRM from OptimaVentures in Dubai, its web app and its apps for agents, owners and tenants.'),
    'delete-account': dict(path='delete-account/', part='67_delete', name='Delete your account', og='home', doc=LG.crm_delete,
        t='Delete your Optima CRM account | Optima CRM',
        d='How to ask for your Optima CRM account and its data to be deleted, for the web app and the apps for agents, owners and tenants.'),
}
# pages whose part has not been written yet are left out
PAGES = {k: v for k, v in PAGES.items() if os.path.exists('parts/%s.html' % v['part']) or v.get('doc')}
for k, p in PAGES.items():
    assert len(p['t']) <= 60 and len(p['d']) <= 158, (k, len(p['t']), len(p['d']))

# ---------- parts ----------
parts = {os.path.basename(p)[:-5]: open(p).read() for p in sorted(glob.glob('parts/*.html'))}
for _k, _p in PAGES.items():
    if _p.get('doc'):
        parts[_p['part']] = '<!-- ================= %s ================= -->\n<div class="view" data-view="%s" id="%s-page" hidden>\n%s\n</div>\n' % (_k.upper(), _k, _k, LG.render(_p['doc'](), 'eb'))
_first = min(p['part'] for p in PAGES.values() if p.get('doc'))
parts[_first] = '<style>\n:root{--lg-a:var(--pu);--lg-t:#fff}\n%s\n</style>\n' % LG.CSS + parts[_first]
# the line icons, placed once at the top of the page
parts['00_head'] = parts['00_head'].replace('{{SPRITE}}', open('parts/sprite.svg').read())
good = open('parts/wa-symbol.svg').read().strip()  # the WhatsApp icon, kept in one place
tpl = open('parts/form.tpl').read()

def fix(s):
    s = re.sub(r'<symbol id="i-wa"[^>]*>.*?</symbol>', lambda m: good, s, flags=re.S)
    for k in ['c', 'd']:
        s = s.replace('{{FORM:%s}}' % k, tpl.replace('{p}', 'f' + k))
    return s

CLIENTS = json.load(open('logos/sizes.json'))
ORDER = ['anqa', 'beacon', 'alsayab', 'ennova', 'smartcube', 'silverkey', 'alfalah']
CLIENTS_HTML = '<ul class="logos" aria-label="Clients">' + ''.join(
    '<li><img src="assets/clients/%s.png" alt="%s" width="%d" height="%d" loading="lazy"></li>' % (k, CLIENTS[k]['name'], CLIENTS[k]['dw'], CLIENTS[k]['dh']) for k in ORDER) + '</ul>'
# client quotes: only add a quote here once the client has approved the wording, name and role
TQ = json.load(open(os.environ.get('TQ_FILE', 'testimonials.json')))
# a client with a video speaks in the video section, so the row of quotes leaves them out
TQ = [t for t in TQ if not t.get('video')]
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
head = head.replace('<title>Optima CRM</title>', '<title>%s</title>' % html.escape(PAGES['home']['t']))
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(PAGES['home']['d']), head)
ICONS = '<link rel="icon" href="assets/favicon-32.png" type="image/png" sizes="32x32">\n<link rel="icon" href="assets/favicon-48.png" type="image/png" sizes="48x48">\n<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">\n'
head = head.replace('<meta name="theme-color" content="#FBF8F3">\n', '<meta name="theme-color" content="#FBF8F3">\n' + ICONS)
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

contact_view, tail = parts['70_contact'].split('</main>', 1)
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
    '@type': 'Organization', '@id': COMPANY + '/#org', 'name': 'OptimaVentures', 'legalName': 'OptimaVentures Consultancy FZCO',
    'url': COMPANY + '/', 'logo': COMPANY + '/assets/ov-logo.png', 'email': 'info@optimaventures.ae', 'telephone': '+971508750960',
    'address': {'@type': 'PostalAddress', 'streetAddress': 'Dubai Silicon Oasis', 'addressLocality': 'Dubai', 'addressCountry': 'AE'},
    'contactPoint': {'@type': 'ContactPoint', 'telephone': '+971508750960', 'email': 'info@optimaventures.ae', 'contactType': 'sales', 'areaServed': ['AE', 'SA', 'QA', 'KW', 'BH', 'OM'], 'availableLanguage': 'English'},
}
SITE = {'@type': 'WebSite', '@id': DOMAIN + '/#website', 'url': DOMAIN + '/', 'name': 'Optima CRM', 'publisher': {'@id': COMPANY + '/#org'}, 'inLanguage': 'en'}
APP = {'@type': 'SoftwareApplication', '@id': DOMAIN + '/#app', 'name': 'Optima CRM', 'applicationCategory': 'BusinessApplication', 'applicationSubCategory': 'Real estate CRM',
    'operatingSystem': 'Web, iOS, Android', 'url': DOMAIN + '/', 'provider': {'@id': COMPANY + '/#org'}, 'image': DOMAIN + '/assets/og/home.jpg',
    'description': 'Real estate CRM for brokerages, property managers and developers in the UAE and the GCC.',
    'featureList': ['Lead management with Bayut, Property Finder, Dubizzle, Facebook and Instagram lead ads, WhatsApp and website leads', 'Automatic lead assignment by rotation, performance or area',
                    'Follow up reminders and contact rate by agent', 'Account pipeline from lead to client', 'Listings published to portals',
                    'Deal pipeline, digital sales offers, invoicing and commission tracking', 'Tenancy contracts with approvals, Ejari, post dated cheques, rent collection and renewals', 'Maintenance and cleaning tickets',
                    'Off plan unit inventory, sales offers, reservations, SPA and Oqood, payment plans and broker commissions', 'Dashboards for sales, rentals and operations',
                    'Mobile app for agents on iPhone and Android, and apps for owners and tenants']}

def text(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()

def page_url(k): return DOMAIN + '/' + PAGES[k]['path']

def ld(k, body):
    g = [ORG, SITE]
    crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': DOMAIN + '/'}]
    if k != 'home': crumbs.append({'@type': 'ListItem', 'position': 2, 'name': PAGES[k]['name'], 'item': page_url(k)})
    g.append({'@type': 'WebPage', '@id': page_url(k) + '#page', 'url': page_url(k), 'name': PAGES[k]['t'], 'description': PAGES[k]['d'],
              'isPartOf': {'@id': DOMAIN + '/#website'}, 'about': {'@id': DOMAIN + '/#app'}, 'inLanguage': 'en',
              'primaryImageOfPage': DOMAIN + '/assets/og/%s.jpg' % PAGES[k].get('og', k),
              'breadcrumb': {'@type': 'BreadcrumbList', 'itemListElement': crumbs}})
    g.append(APP)
    qa = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', body, re.S)
    if qa:
        g.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': text(q), 'acceptedAnswer': {'@type': 'Answer', 'text': text(a)}} for q, a in qa]})
    return '<script type="application/ld+json">%s</script>' % json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

def links(s, k, root):
    def href(m):
        x = m.group(1)
        if x == 'home': return 'href="%s"' % (root or './')
        if x == 'contact': return 'href="%s%s" data-demo' % (root, PAGES['contact']['path'])
        if x in PAGES: return 'href="%s%s"' % (root, PAGES[x]['path'])
        w = id_view.get(x)
        if w and w != k: return 'href="%s%s#%s"' % (root, PAGES[w]['path'], x)
        return m.group(0)
    s = re.sub(r'href="#([^"]+)"', href, s)
    s = s.replace('src="assets/', 'src="%sassets/' % root).replace('href="assets/', 'href="%sassets/' % root).replace('data-img="assets/', 'data-img="%sassets/' % root).replace('poster="assets/', 'poster="%sassets/' % root)
    s = s.replace('data-video="videos/', 'data-video="%svideos/' % root)
    return s

pages_written = []
for k, p in PAGES.items():
    root = '' if k == 'home' else '../'  # every other page is one folder down
    h = take_styles(parts['00_head'])
    styles.clear()
    h = re.sub(r'<meta name="claude:search"[^>]*>\n', '', h)
    h = h.replace('<title>%s</title>' % html.escape(PAGES['home']['t']), '<title>%s</title>' % html.escape(p['t']))
    h = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(p['d']), h)
    url, img = page_url(k), DOMAIN + '/assets/og/%s.jpg' % p.get('og', k)
    extra = (
        '<link rel="canonical" href="%s">\n' % url +
        '<meta property="og:type" content="website">\n<meta property="og:site_name" content="Optima CRM">\n<meta property="og:locale" content="en_AE">\n' +
        '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n' % (html.escape(p['t']), html.escape(p['d'])) +
        '<meta property="og:url" content="%s">\n<meta property="og:image" content="%s">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n' % (url, img) +
        '<meta name="twitter:card" content="summary_large_image">\n' +
        '<link rel="preload" href="%sassets/fonts/lora-var.woff" as="font" type="font/woff" crossorigin>\n' % root +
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
h = h.replace('<title>%s</title>' % html.escape(PAGES['home']['t']), '<title>Page not found | Optima CRM</title>')
h = h.replace('<script>document.documentElement', '<meta name="robots" content="noindex">\n<link rel="stylesheet" href="/assets/site.css?v=%s">\n' % VER['css'] + '<script>document.documentElement')
h = h.replace('<body>', '<body data-page="404">')
t = take_styles(tail); styles.clear()
nf_view = '<div class="view" data-view="404" id="nf-page">\n%s\n</div>\n' % LG.render(LG.not_found([('Home', '#home'), ('Lead Management', '#lead-management'), ('Brokerage Platform', '#brokerage-platform'), ('Property Management', '#property-management'), ('Developer Platform', '#developer-platform'), ('Book a demo', '#contact')]), 'eb')
open(OUT + '/404.html', 'w').write(links(h + nf_view + t + '<script src="/assets/site.js?v=%s"></script>\n</body>\n</html>\n' % VER['js'], '404', '/'))

# sitemap, robots
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for k in PAGES:
    sm += '  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % (page_url(k), TODAY)
sm += '</urlset>\n'
open(OUT + '/sitemap.xml', 'w').write(sm)
open(OUT + '/robots.txt', 'w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % DOMAIN)

# copy only the assets the site uses
used = set()
for f in pages_written + [OUT + '/assets/site.css']:
    s = open(f).read()
    used |= set(re.findall(r'assets/([A-Za-z0-9_./-]+\.(?:png|jpg|webp|svg|woff2?|mp4))', s))
    used |= set(re.findall(r'url\((fonts/[^)]+)\)', s))
    used |= set(re.findall(r'url\(([A-Za-z0-9_-]+\.(?:png|jpg|webp|svg))\)', s))
for u in sorted(used):
    src = 'assets/' + u
    if os.path.exists(src):
        os.makedirs(os.path.dirname(OUT + '/assets/' + u), exist_ok=True)
        shutil.copy(src, OUT + '/assets/' + u)
    elif not u.startswith('og/') and u not in ('ov-logo.png', 'world-dots.webp'):  # the company logo is linked from optimaventures.ae; the world map is not used here
        print('missing asset:', u)
print('launch:', len(pages_written), 'pages,', len(used), 'assets')
