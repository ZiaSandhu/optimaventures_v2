"""Writes the page parts of the Optima CRM product site, V4 (the building, messy desks and people stories).

The words and screens come from the approved Optima CRM page on the company site (read by source.py).
The drawings come from skyline.py. Run this, then build.py.
"""
import os, re, html
import source as S
import skyline as K

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'parts')
CSS = os.path.join(HERE, '..', 'css')

WA_ICON = '<svg class="wa" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-wa"/></svg>'
WA_BTN = '<a class="btn ghost" href="https://wa.me/971508750960" target="_blank" rel="noopener">%sChat on WhatsApp</a>' % WA_ICON
SIZES = {'shots/pm-occupancy.webp': (1600, 1000), 'shots/pm-collections.webp': (1600, 1000), 'shots/pm-renewals.webp': (1600, 1000), 'shots/pm-maintenance.webp': (1600, 1000),
         'crm-leads-hd.webp': (1920, 890), 'crm-listings-hd.webp': (1880, 860), 'crm-contracts-hd.webp': (1900, 876),
         'crm-inventory-hd.webp': (1884, 948), 'crm-pipeline-hd.webp': (1463, 1128), 'crm-agent-phone-hd.webp': (739, 1600),
         'crm-connected.webp': (1600, 721)}
for k in ['agent-inquiries', 'agent-inquiry', 'agent-match', 'owner-home', 'owner-money', 'owner-unit', 'tenant-home', 'tenant-payments', 'tenant-request']:
    SIZES['app-%s.webp' % k] = (640, 1340)
for k in ['leads', 'listings', 'contracts', 'inventory']:
    SIZES['card-%s.webp' % k] = (800, 450)

PARTS = ['lead-management', 'brokerage-platform', 'property-management', 'developer-platform']
CARD_IMG = {'lead-management': 'card-leads.webp', 'brokerage-platform': 'card-listings.webp', 'property-management': 'card-contracts.webp', 'developer-platform': 'card-inventory.webp'}
FLOOR = {'lead-management': ('G', 'Ground floor'), 'brokerage-platform': ('1', 'Floor 1'), 'property-management': ('2', 'Floor 2'), 'developer-platform': ('3', 'Floor 3')}
WHO = {'lead-management': 'Every team', 'brokerage-platform': 'For brokerages', 'property-management': 'For property managers', 'developer-platform': 'For developers'}
KEY_FEATURES = {  # the same chips as the Optima CRM block on the company home page
    'lead-management': ['Portal, WhatsApp and website leads', 'Facebook and Instagram lead ads', 'Automatic assignment', 'Mobile app for agents'],
    'brokerage-platform': ['Listings published to portals', 'Deal pipeline', 'Sales offers', 'Agent activity'],
    'property-management': ['Tenancy contracts', 'Ejari', 'Post dated cheques', 'Renewals', 'Maintenance and cleaning', 'Owner and tenant apps'],
    'developer-platform': ['Unit inventory', 'Reservations', 'SPA and Oqood', 'Payment plans', 'Broker commissions'],
}


def img(src, alt='', lazy=True, cls=''):
    w, h = SIZES[src]
    return '<img%s src="assets/%s" alt="%s" width="%d" height="%d"%s>' % (' class="%s"' % cls if cls else '', src, html.escape(alt), w, h, ' loading="lazy"' if lazy else '')


def ico(name, cls='ico'):
    return '<span class="%s" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#ni-%s"/></svg></span>' % (cls, name)


KEEP = {'faq', 'pricing', 'ai', 'ai-lead-management', 'ai-brokerage-platform', 'ai-property-management', 'ai-developer-platform', 'app-agents', 'app-owners', 'app-tenants'}


def ids(h, sfx):
    """Each view keeps its own ids in the one file preview. Ids other pages link to keep their name."""
    # drawing gradients are the same wherever they appear, so they keep their names too
    for n in set(re.findall(r'\sid="([^"]+)"', h)) - KEEP - set(re.findall(r'url\(#([^)]+)\)', h)):
        h = re.sub(r'(\s(?:id|aria-labelledby|aria-controls|for)=")%s"' % re.escape(n), r'\g<1>%s-%s"' % (n, sfx), h)
    return h


def view(key, body, sfx, style=''):
    return '<!-- ================= %s ================= -->\n<div class="view" data-view="%s" id="%s-page" hidden>\n%s%s</div>\n' % (
        key.upper(), key, key, ('<style>\n%s\n</style>\n' % style) if style else '', ids(body, sfx))


def faq(questions, title, sid=None):
    return ('<section class="sec fq"%s>\n  <div class="wrap fq-g">\n    <div><p class="eb">Questions</p><h2 class="h2">%s</h2>'
            '<p class="lead">Anything else, ask our Dubai team on WhatsApp. A person replies.</p>'
            '<a class="btn ghost" href="https://wa.me/971508750960" target="_blank" rel="noopener">%s+971 50 875 0960</a></div>\n'
            '    <div class="fq-l">%s</div>\n  </div>\n</section>\n'
            % (' id="%s"' % sid if sid else '', title, WA_ICON, ''.join(S.FAQ_BY_Q[q] for q in questions)))


def clients():
    return ('<section class="sec cl">\n  <div class="wrap">\n    <div class="sec-h"><div><p class="eb">Our clients</p><h2 class="h2">Real estate companies that run on Optima CRM</h2></div>'
            '<p class="lead">Brokerages and agencies in Dubai, Sharjah and Ajman.</p></div>\n    {{CLIENTS}}\n    {{TESTIMONIALS}}\n  </div>\n</section>\n')


HUB = re.findall(r'<li class="hb-n"[^>]*>.*?<use href="#ni-([\w-]+)"/>.*?<h3>(.*?)</h3><span class="tip[^"]*">(.*?)</span></li>', S.SEC['ax'], re.S)
STEPS = re.findall(r'<li class="j-step">.*?<use href="#ni-([\w-]+)"/>.*?<h3 class="j-h">(.*?)</h3><p class="j-line">(.*?)</p></li>', S.SEC['su'], re.S)


def amenities():
    li = ''.join('<li class="rv">%s<b>%s</b><span>%s</span></li>' % (ico(i), t, d) for i, t, d in HUB)
    return ('<section class="sec am">\n  <div class="wrap">\n    <div class="sec-h"><div><p class="eb">Amenities</p><h2 class="h2">Comes with <em>every</em> part you use</h2></div>'
            '<p class="lead">Like the amenities of a good building: there on every floor, whichever part you start with.</p></div>\n'
            '    <ul class="am-g">%s</ul>\n  </div>\n</section>\n' % li)


def moving_in():
    li = ''.join('<li class="rv">%s<h3>%s</h3><p>%s</p></li>' % (ico(i), t, d) for i, t, d in STEPS)
    return ('<section class="sec mv">\n  <div class="wrap">\n    <div class="sec-h"><div><p class="eb">Moving in</p><h2 class="h2">How we set up Optima CRM for you</h2></div>'
            '<p class="lead">Done with you by our Dubai team.</p></div>\n'
            '    <ol class="mv-l">%s<li class="mv-end rv">%s<h3>Your team is in</h3><p>Working in Optima CRM, with our team a message away</p></li></ol>\n  </div>\n</section>\n' % (li, ico('door')))


# ---------- the hero: a city at golden hour; windows light up as things happen ----------
PERSONA = [
    ('brokerage', 'Brokerages', 'brokerage-platform', [
        ('lead', 'Bayut', 'New portal lead', 'Assigned to an agent automatically'),
        ('list', 'Listing', 'Published', 'To Bayut, Property Finder and Dubizzle'),
        ('doc', 'Sales offer', 'Offer sent', 'To the client from the system'),
        ('coin', 'Commission', 'Invoiced', 'Tracked to payment')]),
    ('pm', 'Property managers', 'property-management', [
        ('lease', 'Tenancy', 'Contract approved', 'Checked before it goes live'),
        ('cheque', 'Post dated cheques', 'Cheque bounced', 'Flagged on the contract'),
        ('renew', 'Renewals', 'Lease renewal due', 'Reminder sent before it runs out'),
        ('tool', 'Maintenance', 'Repair request', 'Tracked as a ticket for the unit')]),
    ('dev', 'Developers', 'developer-platform', [
        ('unit', 'Inventory', 'Unit reserved', 'Availability updated for your brokers'),
        ('doc', 'Sales offer', 'Offer sent', 'Directly or through a broker'),
        ('cal', 'Payment plan', 'Instalment due', 'Invoiced and tracked, cheques included'),
        ('coin', 'Broker commission', 'Commission tracked', 'For the agency that brought the buyer')]),
]


def hero():
    svg, anchors = K.hero()
    pins = []
    for p, _, _, items in PERSONA:
        x, y = anchors[p]
        for i, (ic, em, b, sm) in enumerate(items):
            pins.append('<li class="pin%s" data-p="%s" style="--x:%s%%;--y:%s%%"><span class="pc">%s<span><em>%s</em><b>%s</b><small>%s</small></span></span></li>'
                        % (' r' if x > 80 else '', p, x, y, ico(ic, 'pin-i'), em, b, sm))
    who = ''.join('<button type="button" data-p="%s" aria-pressed="%s">%s</button>' % (p, 'true' if i == 0 else 'false', label) for i, (p, label, _, _) in enumerate(PERSONA))
    lines = ''.join('<p class="who-l" data-p="%s"%s>%s <a class="go" href="#%s">See %s</a></p>'
                    % (p, '' if i == 0 else ' hidden', S.PARTS[k]['p'], k, S.PARTS[k]['name']) for i, (p, _, k, _) in enumerate(PERSONA))
    return '''<section class="hero" data-hero>
  <div class="wrap hero-in">
    <p class="eb">Real estate CRM for the UAE and the GCC</p>
    <h1>Built for the way <em>real estate</em> works in the UAE.</h1>
    <p class="lead">One real estate CRM for brokerages, property managers and developers. Portal leads, listings, deals, tenancies, cheques and off plan sales in one place.</p>
    <div class="who" role="group" aria-label="Show Optima CRM for"><span>Show me Optima CRM for</span>%s</div>
    <div class="who-ls" aria-live="polite">%s</div>
    <div class="btns"><a class="btn pu" href="#contact">Book a demo</a>%s</div>
  </div>
  <div class="city" data-p="brokerage"><div class="city-in">
    %s
    <ul class="pins" aria-hidden="true">%s</ul>
  </div></div>
</section>
''' % (who, lines, WA_BTN, svg, ''.join(pins))


def marquee():
    items = ['Bayut', 'Property Finder', 'Dubizzle', 'Facebook and Instagram lead ads', 'WhatsApp', 'Website forms', 'iPhone and Android']
    row = ''.join('<li>%s</li>' % i for i in items)
    return ('<section class="mq" aria-label="Where leads come from"><div class="wrap mq-in"><p>Leads arrive from</p>'
            '<div class="mq-v"><ul class="mq-r">%s</ul><ul class="mq-r" aria-hidden="true">%s</ul></div></div></section>\n' % (row, row))


def tower_section():
    panels = []
    for k in PARTS:
        d = S.PARTS[k]
        n, fl = FLOOR[k]
        panels.append('''<article class="tw-p rv" data-floor="%s" data-n="%s">
      <p class="tw-f"><b>%s</b>%s · %s</p>
      <h3 class="tw-n">%s</h3>
      <p class="tw-h">%s</p>
      <p>%s</p>
      <ul class="chips">%s</ul>
      <a class="tw-shot" href="#%s"><span class="bar"><i></i><i></i><i></i></span>%s</a>
      <a class="go" href="#%s">See %s</a>
    </article>''' % (k, n, n, fl, WHO[k], d['name'], d['h'], d['p'], ''.join('<li>%s</li>' % c for c in KEY_FEATURES[k]), k, img(CARD_IMG[k], 'Optima CRM %s screen' % d['name']), k, d['name']))
    labels = ''.join('<li data-floor="%s"><b>%s</b>%s</li>' % (k, FLOOR[k][0], S.PARTS[k]['name']) for k in reversed(PARTS))
    return '''<section class="sec tw">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Inside Optima CRM</p><h2 class="h2">One building. <em>Four floors.</em></h2></div><p class="lead">Every part shares the same contacts, properties and users. Start on one floor and add more when you are ready.</p></div>
    <div class="tw-g">
      <div class="tw-side" aria-hidden="true">
        <div class="tw-st">
          <p class="lift"><span>Floor</span><b data-lift>G</b></p>
          <div class="tw-b">%s<ul class="tw-lb">%s</ul></div>
        </div>
      </div>
      <div class="tw-ps">%s</div>
    </div>
  </div>
</section>
''' % (K.tower(), labels, '\n    '.join(panels))


def apps_section(title=True):
    cards = ''.join(S.APP[k].replace('<div class="app-st rv">', '<div class="app-st">') for k in ['app-agents', 'app-owners', 'app-tenants'])
    return ('<section class="sec ap">\n  <div class="wrap">\n    <div class="sec-h"><div><p class="eb">Mobile apps</p><h2 class="h2">An app for agents, <em>owners</em> and <em>tenants</em></h2></div>'
            '<p class="lead">The agent app on iPhone and Android, and apps for your owners and tenants. <a class="go" href="#mobile-apps">See the mobile apps</a></p></div>\n'
            '    <div class="ap-g">%s</div>\n  </div>\n</section>\n' % cards)


def home():
    out = hero() + marquee() + tower_section() + apps_section() + amenities() + clients() + moving_in()
    out += faq(list(S.FAQ_BY_Q), 'Questions about Optima CRM', sid='faq')
    return view('home', out, 'h')


# ---------- book a demo, pricing, the closing band, footer and the demo panel ----------
def contact():
    body = '''<section class="ct">
  <div class="ct-sky" aria-hidden="true">%s</div>
  <div class="wrap ct-g">
    <div class="ct-t">
      <p class="eb">Book a demo</p>
      <h1 class="h1">See Optima CRM with <em>your own</em> examples.</h1>
      <p class="lead">A person from our Dubai team replies to agree a time. The demo is built around your own business: your leads and listings, the buildings you manage, or your projects and units.</p>
      <div class="ct-for"><p>What would you like to see?</p><div class="ct-pk" role="group" aria-label="What would you like to see?"><button type="button" data-pick="Brokerage Platform" aria-pressed="false">Brokerages</button><button type="button" data-pick="Property Management" aria-pressed="false">Property managers</button><button type="button" data-pick="Developer Platform" aria-pressed="false">Developers</button><button type="button" data-pick="Lead Management" aria-pressed="false">Lead Management</button></div><small>Pick one and the form asks the questions that fit your business.</small></div>
      <ul class="chs">
        <li><a href="https://wa.me/971508750960" target="_blank" rel="noopener">%s<span><b>+971 50 875 0960</b><small>WhatsApp and phone</small></span></a></li>
        <li><a href="mailto:info@optimaventures.ae">%s<span><b>info@optimaventures.ae</b><small>Email</small></span></a></li>
        <li><a href="https://www.google.com/maps/search/?api=1&amp;query=Dubai+Silicon+Oasis%%2C+Dubai" target="_blank" rel="noopener">%s<span><b>Dubai Silicon Oasis</b><small>Dubai, UAE · Open in Maps</small></span></a></li>
        <li><div>%s<span><b><time data-tz="Asia/Dubai"></time></b><small>Dubai time now</small></span></div></li>
      </ul>
    </div>
    <div class="fpanel"><h2>Request your demo</h2><p>Takes about a minute. We reply to agree a time.</p>{{FORM:c}}</div>
  </div>
</section>
<section class="sec nx">
  <div class="wrap">
    <div class="sec-h one"><div><p class="eb">What happens next</p><h2 class="h2">From your request to a quote</h2></div></div>
    <ol class="nx-l">
      <li class="rv"><small>We reply</small><h3>A person, not a bot</h3><p>Someone from our Dubai team replies on WhatsApp or email to agree a time that suits you.</p></li>
      <li class="rv"><small>Your demo</small><h3>With your own examples</h3><p>A walkthrough built around your own leads, listings, buildings or projects, so you see how your team would use it.</p></li>
      <li class="rv"><small>Your quote</small><h3>A clear quote in AED</h3><p>For the parts you need and the size of your team, with setup and training explained.</p></li>
    </ol>
  </div>
</section>
<section class="sec pr" id="pricing" aria-labelledby="prH">
  <div class="wrap pr-g">
    <div>
      <p class="eb">Pricing</p>
      <h2 class="h2" id="prH">A quote in AED, for the parts you use</h2>
      <p class="lead">It depends on which parts you use and the size of your team. Book a demo and we will send you a quote in AED.</p>
      <div class="btns"><a class="btn pu" href="#contact">Book a demo</a>%s</div>
    </div>
    <ul class="pr-l">
      <li class="rv">%s<b>The parts you use</b><p>Lead Management, Brokerage Platform, Property Management or Developer Platform. Start with one and switch on more when you are ready.</p></li>
      <li class="rv">%s<b>The size of your team</b><p>The demo form asks about your agents, units or projects, so the quote fits your business.</p></li>
      <li class="rv">%s<b>Setup and training explained</b><p>Your quote shows how we set up the system and train your team.</p></li>
    </ul>
  </div>
</section>
''' % (K.line_skyline(), WA_ICON, ico('reg', 'ci'), ico('pin', 'ci'), ico('clock', 'ci'), WA_BTN, ico('rows'), ico('users'), ico('doc'))
    body = body.replace(ico('reg', 'ci'), '<span class="ci" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></span>', 1)
    body += moving_in()
    body += faq(['How is it priced?', 'Can we start with one part and add more later?', 'Can you move our data from spreadsheets?', 'Who owns our data?', 'Do you serve real estate companies outside the UAE?'], 'Questions before you book')
    return '<!-- ================= CONTACT ================= -->\n<div class="view" data-view="contact" id="contact-page" hidden>\n%s</div>\n' % ids(body, 'c')


def footer():
    return '''</main>

<footer id="footer">
  <section class="close ph-bg" aria-labelledby="clH">
    <div class="close-pic" aria-hidden="true"><img src="assets/photos/marina-night.webp" alt="" width="2000" height="1333" loading="lazy" decoding="async"></div>
    <div class="close-sky" aria-hidden="true">%s</div>
    <div class="wrap close-g">
      <div>
        <p class="eb">Book a demo</p>
        <h2 class="h2" id="clH">One demo. Your own examples. <em>A quote in AED.</em></h2>
        <p class="lead">Tell us what you want to see. We build the demo around your business.</p>
        <div class="btns"><a class="btn pu" href="#contact">Book a demo</a>%s</div>
      </div>
      <ul class="close-c">
        <li><a href="https://wa.me/971508750960" target="_blank" rel="noopener"><small>WhatsApp and phone</small><b>+971 50 875 0960</b></a></li>
        <li><a href="mailto:info@optimaventures.ae"><small>Email</small><b>info@optimaventures.ae</b></a></li>
        <li><a href="https://www.google.com/maps/search/?api=1&amp;query=Dubai+Silicon+Oasis%%2C+Dubai" target="_blank" rel="noopener"><small>Office · Open in Maps</small><b>Dubai Silicon Oasis, UAE</b></a></li>
        <li><div><small>Dubai time now</small><b><time data-tz="Asia/Dubai"></time></b></div></li>
      </ul>
    </div>
  </section>
  <div class="ft">
    <div class="wrap">
      <div class="ft-top">
        <div class="ft-b">
          <a class="logo" href="#home" aria-label="Optima CRM home"><img src="assets/ocrm-mark.webp" alt="" width="96" height="96" loading="lazy"><span>Optima CRM</span></a>
          <p>The real estate CRM for brokerages, property managers and developers in the UAE, Saudi Arabia and the GCC. Made, set up and supported by <a href="https://optimaventures.ae" target="_blank" rel="noopener">OptimaVentures</a> in Dubai Silicon Oasis.</p>
        </div>
        <nav aria-label="Optima CRM"><h3>Optima CRM</h3><ul><li><a href="#lead-management">Lead Management</a></li><li><a href="#brokerage-platform">Brokerage Platform</a></li><li><a href="#property-management">Property Management</a></li><li><a href="#developer-platform">Developer Platform</a></li><li><a href="#mobile-apps">Mobile apps</a></li></ul></nav>
        <nav aria-label="Get started"><h3>Get started</h3><ul><li><a href="#contact">Book a demo</a></li><li><a href="#pricing">Pricing</a></li><li><a href="#faq">Questions</a></li><li><a href="https://wa.me/971508750960" target="_blank" rel="noopener">WhatsApp</a></li></ul></nav>
        <nav aria-label="Company"><h3>Company</h3><ul><li><a href="https://optimaventures.ae" target="_blank" rel="noopener">OptimaVentures</a></li><li><a href="https://optimaventures.ae/about/" target="_blank" rel="noopener">About us</a></li><li><a href="https://optimaventures.ae/contact/" target="_blank" rel="noopener">Contact</a></li></ul></nav>
      </div>
      <div class="ft-grp">
        <p>The Optima group</p>
        <div><b>Marbella</b><time data-tz="Europe/Madrid"></time><small>OptimaSys · Spain and Europe, technology</small></div>
        <div class="us"><b>Dubai</b><time data-tz="Asia/Dubai"></time><small>OptimaVentures · UAE, Saudi Arabia and the GCC</small></div>
        <div><b>Lahore</b><time data-tz="Asia/Karachi"></time><small>OptimaGeeks · research and development</small></div>
      </div>
      <div class="ft-low">
        <span>© 2026 OptimaVentures Consultancy FZCO</span>
        <nav aria-label="Legal"><a href="#privacy-policy">Privacy Policy</a><a href="#terms">Terms and Conditions</a><a href="#delete-account">Delete your account</a><button type="button" class="totop" id="toTop">Back to top</button></nav>
      </div>
    </div>
  </div>
</footer>

<dialog class="dw" id="dw" aria-labelledby="dwT">
  <div class="dw-in">
    <div class="dw-h">
      <p class="eb">Book a demo</p>
      <h2 id="dwT">See Optima CRM with your own examples</h2>
      <p>Takes about a minute. A person from our Dubai team replies to agree a time, and the demo is built around your business.</p>
      <button class="dw-x" type="button" id="dwX">Close</button>
    </div>
    {{FORM:d}}
    <p class="dw-or">Prefer WhatsApp? <a href="https://wa.me/971508750960" target="_blank" rel="noopener">Message +971 50 875 0960</a></p>
  </div>
</dialog>
''' % (K.line_skyline(), WA_BTN)


def css(name):
    return '<style>\n%s\n</style>\n' % open(os.path.join(CSS, name)).read()


if __name__ == '__main__':
    import sys
    sys.path.insert(0, HERE)
    import v4pages
    me = sys.modules[__name__]
    files = {'10_home.html': css('home.css') + css('home3.css') + css('v4.css') + v4pages.home(me)}
    files['70_contact.html'] = css('contact.css') + css('mobile.css') + contact() + footer()
    files.update(v4pages.all_pages(me))
    js = open(os.path.join(HERE, 'site.js')).read().replace('/*{{FORM_JS}}*/', open(os.path.join(HERE, 'form_js.txt')).read())
    js = js.replace('/*{{PAGE_JS}}*/', open(os.path.join(HERE, 'pages.js')).read() + open(os.path.join(HERE, 'v4.js')).read())
    files['90_js.html'] = '<script>\n' + js + '</script>\n</body>\n</html>\n'
    for f, s in files.items():
        open(os.path.join(OUT, f), 'w').write(s)
        print(f, len(s) // 1024, 'KB')
