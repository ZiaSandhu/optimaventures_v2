"""Writes the page parts of the Optima CRM product site (parts/10_*.html to 70_*.html).

Every product word and screen comes from the approved Optima CRM page on the company site
(src/parts/30_crm.html, read by source.py), so the two sites always say the same thing.
Run it after a change there, then run build.py.
"""
import os, re, html
import source as S

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parts')
WA = '<a class="btn line" href="https://wa.me/971508750960" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-wa"/></svg><span><span class="t">Chat on </span>WhatsApp</span></a>'
WA_NUM = '<a class="btn line" href="https://wa.me/971508750960" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-wa"/></svg>+971 50 875 0960</a>'
SIZES = {'crm-leads-hd.webp': (1920, 890), 'crm-listings-hd.webp': (1880, 860), 'crm-contracts-hd.webp': (1900, 876),
         'crm-inventory-hd.webp': (1884, 948), 'crm-pipeline-hd.webp': (1463, 1128), 'crm-agent-phone-hd.webp': (739, 1600)}
for k in ['agent-inquiries', 'agent-inquiry', 'agent-match', 'owner-home', 'owner-money', 'owner-unit', 'tenant-home', 'tenant-payments', 'tenant-request']:
    SIZES['app-%s.webp' % k] = (640, 1340)

for k in ['leads', 'listings', 'contracts', 'inventory']:
    SIZES['card-%s.webp' % k] = (800, 450)
CARD_IMG = {'lead-management': 'card-leads.webp', 'brokerage-platform': 'card-listings.webp', 'property-management': 'card-contracts.webp', 'developer-platform': 'card-inventory.webp'}

PAGE_KEYS = ['lead-management', 'brokerage-platform', 'property-management', 'developer-platform']


KEEP = {'faq', 'pricing', 'prH'}


def ids(h, sfx, keep=()):
    """Each view keeps its own ids, so the one file preview never has the same id twice.
    Ids that other pages link to (the questions, pricing, each app) keep their name."""
    names = set(re.findall(r'\sid="([^"]+)"', h)) - KEEP - set(keep)
    for n in names:
        h = re.sub(r'(\s(?:id|aria-labelledby|aria-controls|for)=")%s"' % re.escape(n), r'\g<1>%s-%s"' % (n, sfx), h)
    return h


def img(src, alt='', lazy=True, cls=''):
    w, hgt = SIZES[src]
    return '<img%s src="assets/%s" alt="%s" width="%d" height="%d"%s>' % (' class="%s"' % cls if cls else '', src, html.escape(alt), w, hgt, ' loading="lazy"' if lazy else '')


def faq(questions, title, sid=None):
    return ('<section class="sec"%s>\n  <div class="wrap faq-grid">\n    <div><p class="mk">Questions</p><h2 class="h2">%s</h2>'
            '<p class="lead">Anything else, ask our Dubai team on WhatsApp. A person replies.</p>%s</div>\n    <div class="faq">\n      %s\n    </div>\n  </div>\n</section>\n'
            % (' id="%s"' % sid if sid else '', title, WA_NUM, '\n      '.join(S.FAQ_BY_Q[q] for q in questions)))


# ---------- the four parts, as cards that open their page ----------
CHIPS = {  # the same chips as the Optima CRM block on the company home page
    'lead-management': ['Portal, WhatsApp and website leads', 'Facebook and Instagram lead ads', 'Automatic assignment', 'Mobile app for agents'],
    'brokerage-platform': ['Listings published to portals', 'Deal pipeline', 'Sales offers', 'Agent activity'],
    'property-management': ['Tenancy contracts', 'Ejari', 'Post dated cheques', 'Renewals', 'Maintenance and cleaning', 'Owner and tenant apps'],
    'developer-platform': ['Unit inventory', 'Reservations', 'SPA and Oqood', 'Payment plans', 'Broker commissions'],
}


def card(k, chips=True):
    d = S.PARTS[k]
    ch = '<ul class="chips">%s</ul>' % ''.join('<li>%s</li>' % c for c in CHIPS[k]) if chips else ''
    return ('<li><a class="pc" href="#%s"><span class="pc-pic">%s</span><span class="pc-t"><span class="pc-k">%s</span>'
            '<b class="pc-n">%s</b><span class="pc-h">%s</span>%s<span class="pc-go">See %s</span></span></a></li>'
            % (k, img(CARD_IMG[k]), d['aud'], d['name'], d['h'], ch, d['name']))


def cards(keys, chips=True, cls=''):
    return '<ul class="pc-g%s" style="--n:%d">%s</ul>' % (cls, len(keys), ''.join(card(k, chips) for k in keys))


def others(k):
    rest = [x for x in PAGE_KEYS if x != k]
    return ('<section class="sec pcs-o">\n  <div class="wrap">\n    <div class="ms-ih"><div><p class="mk">The other parts</p><h2 class="h2">Start with one part. Add more when you are ready.</h2></div>'
            '<p class="lead">Every part shares the same contacts, properties and users, so you can switch on more when you are ready.</p></div>\n    %s\n  </div>\n</section>\n' % cards(rest, chips=False))


# ---------- the hero: same blade as every page of the company site ----------
def poster(cls, kicker, top, bottom, rest, vis, notes, lead, chips, module, dot='lead'):
    nl = ''.join('<li%s data-ic="%s"><em>%s</em><b>%s</b><small>%s</small></li>' % (' class="n%d"' % i if i < 3 else '', ic, em, b, sm)
                 for i, (ic, em, b, sm) in enumerate(notes))
    return '''<section class="bh" data-bh>
  <div class="bh-stage">
    <div class="bh-cover" aria-hidden="true"></div>
    <div class="wrap bh-body">
    <div class="poster crm %s">
      <h1 class="mk p-k"><span class="p-id"><img src="assets/optima-crm-logo.webp" alt="" width="112" height="111">%s</span></h1>
      <p class="p-h p-a">%s<span class="sr"> %s</span></p>
      <div class="p-vis" data-slant aria-hidden="true">
        <div class="p-beams"></div>
        <div class="p-blade"></div>
        <div class="p-dot"><svg viewBox="0 0 24 24"><use href="#ni-%s"/></svg></div>
        <div class="p-obj">
          %s
          <ul class="p-notes">%s</ul>
        </div>
      </div>
      <p class="p-h p-b" aria-hidden="true">%s</p>
      <div class="p-low">
        <p class="p-lead">%s</p>
        <div class="p-cta"><a class="btn navy" href="#contact"%s>Book a demo</a>%s</div>
        <p class="p-meta">%s</p>
      </div>
    </div>
  </div>
''' % (cls, kicker, ''.join('<span>%s</span>' % t for t in top), rest, dot, vis, nl, ''.join('<span>%s</span>' % t for t in bottom),
       lead, ' data-module="%s"' % module if module else '', WA, ''.join('<span>%s</span>' % c for c in chips))


def blue(mk, h2, cols):
    c = ''.join('<div><small>%s</small><b>%s</b><p>%s</p></div>' % x for x in cols)
    return '''    <div class="bh-next on-blue uae">
      <div class="wrap">
    <p class="mk">%s</p>
    <h2 class="h2">%s</h2>
    <div class="cols" style="--n:%d">%s</div>
      </div>
    </div>
  </div>
</section>
''' % (mk, h2, len(cols), c)


def web(src): return '<div class="web w1">%s</div>' % img(src, lazy=False)
def phone(src): return '<div class="frame f1">%s</div>' % img(src, lazy=False)
def aph(src, n): return '<div class="aph a%d">%s</div>' % (n, img(src, lazy=False))


def view(key, body, sfx, keep=()):
    return '<!-- ================= %s ================= -->\n<div class="view" data-view="%s" id="%s-page" hidden>\n%s</div>\n' % (key.upper(), key, key, ids(body, sfx, keep))


# ---------- the part pages ----------
HERO = {
    'lead-management': dict(
        kicker='Lead Management for real estate teams in the UAE and the GCC',
        top=['Every lead', 'goes to'], bottom=['the right', 'person.'], rest='the right person.',
        vis=web('crm-leads-hd.webp') + aph('app-agent-inquiries.webp', 1),
        notes=[('lead', 'Bayut, Property Finder, Dubizzle', 'New portal lead', 'Assigned to an agent automatically'),
               ('target', 'Facebook and Instagram', 'New lead ad', 'Straight into the CRM'),
               ('bell', 'Follow up', 'Who to call next', 'A reminder on the agent\'s phone'),
               ('chart', 'Manager\'s view', 'Contact rate', 'Leads not yet contacted, for every agent')],
        chips=['Bayut', 'Property Finder', 'Dubizzle', 'Facebook and Instagram', 'WhatsApp', 'Website forms'],
        blue=('Where leads come from', 'Every lead in one place, with its source', [
            ('Portals', 'Bayut, Property Finder and Dubizzle', 'Portal leads arrive on their own and go to an agent the moment they arrive.'),
            ('Lead ads', 'Facebook and Instagram', 'Ad leads come straight into the CRM.'),
            ('Messages and forms', 'WhatsApp and your website', 'Enquiries from your website and WhatsApp in the same list.')])),
    'brokerage-platform': dict(
        kicker='Brokerage Platform for real estate brokerages in the UAE and the GCC',
        top=['List once', 'and publish'], bottom=['to the portals.'], rest='to the portals.',
        vis=web('crm-listings-hd.webp') + phone('crm-agent-phone-hd.webp'),
        notes=[('list', 'Listing', 'Published', 'To Bayut, Property Finder and Dubizzle'),
               ('lead', 'Leads come in', 'Lead from a listing', 'Into the same system, ready to assign'),
               ('doc', 'Sales offer', 'Offer sent', 'To the client from the system'),
               ('coin', 'Commission', 'Invoiced', 'Tracked to payment')],
        chips=['Bayut', 'Property Finder', 'Dubizzle', 'Deals', 'Sales offers', 'Commissions'],
        blue=('Listings', 'Added once, published to every portal', [
            ('One listing hub', 'Added once', 'Every property in one place, for sale or for rent, with its photos and details.'),
            ('Portal publishing', 'Bayut, Property Finder and Dubizzle', 'Publish to all three from one screen.'),
            ('Status on every portal', 'Live, draft, ending or refused', 'With the reason a portal gives.')])),
    'property-management': dict(
        kicker='Property Management for property managers in the UAE and the GCC',
        top=['Tenancies, Ejari', 'and cheques'], bottom=['in one place.'], rest='in one place.',
        vis=web('crm-contracts-hd.webp') + aph('app-tenant-home.webp', 1),
        notes=[('lease', 'Tenancy', 'Contract approved', 'Checked before it goes live'),
               ('cheque', 'Post dated cheques', 'Cheque bounced', 'Flagged on the contract'),
               ('renew', 'Renewals', 'Lease renewal due', 'Reminder sent before it runs out'),
               ('check', 'Maintenance', 'Repair request', 'Tracked as a ticket for the unit')],
        chips=['Tenancy contracts', 'Ejari', 'Post dated cheques', 'Renewals', 'Maintenance', 'Owner and tenant apps'],
        blue=('Built around how the UAE rents', 'Ejari, cheques and renewals are part of the system', [
            ('Ejari', 'Kept with each tenancy', 'Ejari details are recorded with the contract.'),
            ('Post dated cheques', 'Every cheque recorded', 'Collected against the contract value, with bounced cheques flagged.'),
            ('Renewals', 'A reminder before a lease runs out', 'So renewals no longer depend on someone remembering.')])),
    'developer-platform': dict(
        kicker='Developer Platform for off plan sales in the UAE and the GCC',
        top=['Every unit,', 'reservation'], bottom=['and payment plan.'], rest='and payment plan.',
        vis=web('crm-inventory-hd.webp'),
        notes=[('unit', 'Inventory', 'Unit reserved', 'Availability updated for your brokers'),
               ('doc', 'Sales offer', 'Offer sent', 'Directly or through a broker'),
               ('cal', 'Payment plan', 'Instalment due', 'Invoiced and tracked, cheques included'),
               ('coin', 'Broker commission', 'Commission tracked', 'For the agency that brought the buyer')],
        chips=['Unit inventory', 'Reservations', 'SPA and Oqood', 'Payment plans', 'Broker commissions'],
        blue=('Off plan sales', 'Your sales team and your brokers see the same picture', [
            ('Unit inventory', 'Floor by floor', 'Every unit in every project, with its price, scheme and status.'),
            ('Reservations', 'Holds that expire', 'Units held for a buyer, with the date each hold expires.'),
            ('SPA, Oqood and payment plans', 'Kept with each sale', 'The instalment schedule for each sale, with post dated cheques.')])),
}
PART_FAQ = {
    'lead-management': ['Which portals and lead sources does Optima CRM connect to?', 'How are leads assigned to agents?', 'Can managers see what each agent is doing?', 'Does it work on mobile?', 'Can you move our data from spreadsheets?'],
    'brokerage-platform': ['Which portals and lead sources does Optima CRM connect to?', 'Can we send sales offers and raise invoices?', 'Can managers see what each agent is doing?', 'Can we start with one part and add more later?', 'Can you move our data from spreadsheets?'],
    'property-management': ['Does it handle Ejari, cheques and renewals?', 'Does it track maintenance and cleaning?', 'Do owners and tenants get an app?', 'Can we start with one part and add more later?', 'Can you move our data from spreadsheets?'],
    'developer-platform': ['Does it work for off plan sales?', 'Can we start with one part and add more later?', 'Can you move our data from spreadsheets?', 'Who owns our data?', 'How is it priced?'],
}
SFX = {'lead-management': 'lm', 'brokerage-platform': 'bp', 'property-management': 'pm', 'developer-platform': 'dp'}


def part_page(k):
    d, h = S.PARTS[k], HERO[k]
    cls = 'pg-%s' % SFX[k] + (' one' if 'f1' not in h['vis'] and 'aph' not in h['vis'] else '')
    out = poster(cls, h['kicker'], h['top'], h['bottom'], h['rest'], h['vis'], h['notes'], d['p'], h['chips'], d['name'], dot=h['notes'][0][0])
    out += blue(*h['blue'])
    n = len(d['tiles'])
    out += '''
<section class="sec pg-how">
  <div class="wrap">
    <div class="ms-ih"><div><p class="mk">How it works</p><h2 class="h2" id="how">%s</h2></div><p class="lead">%s</p></div>
    %s
  </div>
</section>

<section class="sec ft-sec pg-inc">
  <div class="wrap">
    <div class="ms-ih"><div><p class="mk">Inside %s</p><h2 class="h2" id="inc">What %s includes</h2></div><p class="lead">Hover or tap a tile for details.</p></div>
    %s
    %s
  </div>
</section>
''' % (d['fl_title'], d['h'], d['fl'], d['name'], d['name'], d['fig'], d['inc'].replace('<div class="ft-inc">', '<div class="ft-inc" style="--c:%d">' % (6 if n % 6 == 0 else 4), 1))
    if k == 'lead-management':
        out += '''
<section class="sec pg-sync">
  <div class="wrap">
    <div class="ms-ih"><div><p class="mk">Web and mobile</p><h2 class="h2" id="sync">On the web and on the agent's phone</h2></div><p class="lead">Agents have the Optima CRM app on iPhone and Android alongside the web system. <a class="go" href="#mobile-apps">See the mobile apps</a></p></div>
    <div class="sol-fig" data-slant>%s</div>
  </div>
</section>
''' % S.CRM_BLOCK_HOME[len('<div class="sol-fig">'):-len('</div>')]
    if k == 'property-management':
        out += '''
<section class="sec apps pg-apps">
  <div class="wrap">
    <div class="ms-ih"><div><p class="mk">Owner and tenant apps</p><h2 class="h2" id="apps">Owners and tenants get an app too</h2></div><p class="lead">Owners see their payouts, statements and repairs. Tenants see their lease and cheques, pay by card and send maintenance requests. <a class="go" href="#mobile-apps">See the mobile apps</a></p></div>
    <div class="app-g two">%s%s</div>
  </div>
</section>
''' % (S.APP['app-owners'], S.APP['app-tenants'])
    out += S.SEC['clients'] + '\n'
    out += faq(PART_FAQ[k], 'Questions about %s' % d['name'])
    out += others(k)
    return view(k, out, SFX[k])


# ---------- home ----------
def home():
    hero = S.SEC['hero']
    hero = re.sub(r'\s*<p class="p-foot">.*?</p>', '', hero, flags=re.S)
    apps = S.SEC['apps'].replace('<div><p class="mk">Mobile apps</p><h2 class="h2" id="crmApps">An app for agents, owners and tenants</h2></div>',
                                 '<div><p class="mk">Mobile apps</p><h2 class="h2" id="crmApps">An app for agents, owners and tenants</h2></div><p class="lead"><a class="go" href="#mobile-apps">See the mobile apps</a></p>')
    out = hero + '\n'
    out += S.SEC['cmp'].replace('<span>Each part is shown in detail below.</span>', '<span>Each part has its own page below.</span>') + '\n'
    out += '''<section class="sec pcs">
  <div class="wrap">
    <div class="ms-ih"><div><p class="mk">Inside Optima CRM</p><h2 class="h2" id="parts">Start with one part. Add more when you are ready.</h2></div><p class="lead">Lead Management, Brokerage Platform, Property Management and Developer Platform share the same contacts, properties and users.</p></div>
    %s
  </div>
</section>
''' % cards(PAGE_KEYS)
    out += apps + '\n' + S.SEC['ax'] + '\n' + S.SEC['clients'] + '\n' + S.SEC['su'] + '\n'
    out += faq(list(S.FAQ_BY_Q), 'Questions about Optima CRM', sid='faq')
    return view('home', out, 'h')


# ---------- mobile apps ----------
APPS = [('app-agents', 'Lead Management', ['app-agent-inquiry.webp', 'app-agent-inquiries.webp', 'app-agent-match.webp']),
        ('app-owners', 'Property Management', ['app-owner-unit.webp', 'app-owner-home.webp', 'app-owner-money.webp']),
        ('app-tenants', 'Property Management', ['app-tenant-payments.webp', 'app-tenant-home.webp', 'app-tenant-request.webp'])]


def apps_page():
    out = poster('apps', 'Optima CRM mobile apps for agents, owners and tenants', ['An app for', 'agents,'], ['owners and', 'tenants.'], 'owners and tenants.',
                 aph('app-owner-home.webp', 1) + aph('app-agent-inquiries.webp', 2) + aph('app-tenant-home.webp', 3),
                 [('phone', 'Agent app', 'New inquiry', 'Call or WhatsApp in one tap'),
                  ('check', 'Owner app', 'Repair waiting', 'For the owner\'s decision'),
                  ('card', 'Tenant app', 'Rent paid by card', 'From the tenant app'),
                  ('bell', 'Tenant app', 'Maintenance request', 'With visit times and progress')],
                 'The Optima CRM app for agents on iPhone and Android, and apps for your owners and tenants.',
                 ['iPhone', 'Android', 'Agents', 'Owners', 'Tenants'], '', dot='phone')
    out += blue('Three apps', 'Each app shows what that person needs', [
        ('For agents', 'Every inquiry on the agent\'s phone', 'Call, WhatsApp or send a saved reply in one tap.'),
        ('For owners', 'Owners see their money without calling', 'Payouts, statements and repairs waiting for their decision.'),
        ('For tenants', 'Tenants pay and report from the app', 'Lease, cheques and Ejari, card payments and maintenance requests.')])
    for i, (aid, module, shots) in enumerate(APPS):
        a = S.APP[aid]
        who = re.search(r'<p class="app-who">(.*?)</p>', a).group(1)
        h3 = re.search(r'<h3 class="ft-h">(.*?)</h3>', a).group(1)
        ul = re.search(r'<ul class="app-l">.*?</ul>', a).group(0)
        alts = dict(re.findall(r'src="assets/([^"]+)" alt="([^"]*)"', a))
        st = ''.join(img(s, alts.get(s, ''), cls='ph%d' % j) for j, s in enumerate(shots))
        out += '''
<section class="sec ar%s" id="%s">
  <div class="wrap ar-g">
    <div class="ar-t"><p class="app-who">%s</p><h2 class="h2">%s</h2>%s<div class="btns"><a class="btn navy" href="#contact" data-module="%s">Book a demo</a></div></div>
    <div class="app-st rv">%s</div>
  </div>
</section>
''' % (' r' if i % 2 else '', aid, who, h3, ul, module, st)
    out += faq(['Does it work on mobile?', 'Do owners and tenants get an app?', 'Who owns our data?'], 'Questions about the apps')
    return view('mobile-apps', out, 'ma', keep=('app-agents', 'app-owners', 'app-tenants'))


# ---------- book a demo, with how pricing works ----------
def contact():
    co = open(os.path.join(S.CO, '50_contact.html')).read()
    view_html, tail = co.split('</main>', 1)
    style = re.search(r'<style>.*?</style>', view_html, re.S).group(0)
    nxt = S.find(view_html, '<section class="sec next"')
    nxt = nxt.replace('A walkthrough built around your leads, properties or players, so you see how your team would use it.',
                      'A walkthrough built around your leads and properties, so you see how your team would use it.')
    out = style + '''
<section class="ct">
  <div class="wrap ct-grid">
    <div>
      <p class="mk">Book a demo</p>
      <h1>Book a demo of Optima CRM with our Dubai team.</h1>
      <p class="lead">See Optima CRM with examples from your own business. A person replies to agree a time.</p>
      <ul class="chs">
        <li><a class="ch" href="https://wa.me/971508750960" target="_blank" rel="noopener"><svg class="wa-ic" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-wa"/></svg><span><b>+971 50 875 0960</b><small>WhatsApp and phone</small></span></a></li>
        <li><a class="ch" href="mailto:info@optimaventures.ae"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg><span><b>info@optimaventures.ae</b><small>Email</small></span></a></li>
        <li><a class="ch" href="https://www.google.com/maps/search/?api=1&amp;query=Dubai+Silicon+Oasis%2C+Dubai" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg><span><b>Dubai Silicon Oasis</b><small>Dubai, UAE · Open in Maps</small></span></a></li>
        <li><div class="ch"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg><span><b><time data-tz="Asia/Dubai"></time></b><small>Dubai time now</small></span></div></li>
      </ul>
    </div>
    <div class="ct-form">
      <div class="fpanel">
        <h2>Request your demo</h2>
        <p>Takes about a minute. We reply to agree a time.</p>
        {{FORM:c}}
      </div>
    </div>
  </div>
</section>
''' + nxt + '''
<section class="sec pr" id="pricing" aria-labelledby="prH">
  <div class="wrap pr-g">
    <div>
      <p class="mk">Pricing</p>
      <h2 class="h2" id="prH">A quote in AED, for the parts you use</h2>
      <p class="lead">It depends on which parts you use and the size of your team. Book a demo and we will send you a quote in AED.</p>
      <div class="btns"><a class="btn navy" href="#contact">Book a demo</a>''' + WA + '''</div>
    </div>
    <ul class="pr-l">
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#ni-rows"/></svg></span><b>The parts you use</b><p>Lead Management, Brokerage Platform, Property Management or Developer Platform. Start with one and switch on more when you are ready.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#ni-users"/></svg></span><b>The size of your team</b><p>The demo form asks about your agents, units or projects, so the quote fits your business.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#ni-doc"/></svg></span><b>Setup and training explained</b><p>Your quote shows how we set up the system and train your team.</p></li>
    </ul>
  </div>
</section>
''' + S.SEC['su'] + '\n' + faq(['How is it priced?', 'Can we start with one part and add more later?', 'Can you move our data from spreadsheets?', 'Who owns our data?', 'Do you serve real estate companies outside the UAE?'], 'Questions before you book')
    v = '<!-- ================= CONTACT ================= -->\n<div class="view" data-view="contact" id="contact-page" hidden>\n%s</div>\n' % ids(out, 'c')
    return v, tail


def footer(tail):
    t = tail
    # the footer's brand and links are about Optima CRM; the Optima group stays as it is
    t = re.sub(r'<a class="ft-logo" href="#home" aria-label="OptimaVentures home">.*?</a>',
               '<a class="ft-logo crm-logo" href="#home" aria-label="Optima CRM home"><img src="assets/ocrm-mark.webp" alt="" width="96" height="96" loading="lazy"><span>Optima CRM</span></a>', t, flags=re.S)
    t = re.sub(r'<p class="ft-about">.*?</p>',
               '<p class="ft-about">The real estate CRM for brokerages, property managers and developers in the UAE, Saudi Arabia and the GCC. Made, set up and supported by <a href="https://optimaventures.ae" target="_blank" rel="noopener">OptimaVentures</a> in Dubai Silicon Oasis.</p>', t, flags=re.S)
    t = re.sub(r'\s*<form class="sub" id="subForm".*?</form>', '', t, flags=re.S)
    navs = ('<nav aria-label="Optima CRM"><h3><a href="#home">Optima CRM</a></h3><ul><li><a href="#lead-management">Lead Management</a></li><li><a href="#brokerage-platform">Brokerage Platform</a></li>'
            '<li><a href="#property-management">Property Management</a></li><li><a href="#developer-platform">Developer Platform</a></li><li><a href="#mobile-apps">Mobile apps</a></li></ul></nav>\n'
            '        <nav aria-label="Get started"><h3>Get started</h3><ul><li><a href="#contact">Book a demo</a></li><li><a href="#pricing">Pricing</a></li><li><a href="#faq">Questions</a></li>'
            '<li><a href="https://wa.me/971508750960" target="_blank" rel="noopener">WhatsApp</a></li></ul></nav>\n'
            '        <nav aria-label="Company"><h3>Company</h3><ul><li><a href="https://optimaventures.ae" target="_blank" rel="noopener">OptimaVentures</a></li>'
            '<li><a href="https://optimaventures.ae/about/" target="_blank" rel="noopener">About us</a></li><li><a href="https://optimaventures.ae/contact/" target="_blank" rel="noopener">Contact</a></li></ul></nav>')
    t = re.sub(r'<nav aria-label="Optima CRM">.*?<nav aria-label="Company">.*?</nav>', navs, t, flags=re.S)
    t = t.replace('<p>Takes about a minute. A person from our Dubai team replies to agree a time, and the demo is built around your business.</p>',
                  '<p>Takes about a minute. A person from our Dubai team replies to agree a time, and the demo is built around your business.</p>')
    t = t.replace('<h2 id="dwT">See it with your own examples</h2>', '<h2 id="dwT">See Optima CRM with your own examples</h2>')
    return t


if __name__ == '__main__':
    files = {
        '10_home.html': home(),
        '20_lead.html': part_page('lead-management'),
        '30_brokerage.html': part_page('brokerage-platform'),
        '40_property.html': part_page('property-management'),
        '50_developer.html': part_page('developer-platform'),
        '60_apps.html': apps_page(),
    }
    v, tail = contact()
    files['70_contact.html'] = v + '</main>' + footer(tail)
    # the Optima CRM styles from the company page, plus the callouts, setup steps and client heading from its home page, sit with the home view
    css = '<style>\n' + S.CRM_CSS.strip('\n') + '\n' + S.css_rules(S.HOME_CSS, r'\.(sol-fig|sol-pic|co|jrny|j-step|j-h|j-line|j-dot|clients-head|logos|logos-n|tq[\w-]*)\b|(^|,)\s*\.ico\b') + '\n</style>\n'
    files['10_home.html'] = files['10_home.html'].replace('<div class="view" data-view="home" id="home-page" hidden>\n',
                                                          '<div class="view" data-view="home" id="home-page" hidden>\n' + css, 1)
    for f, s in files.items():
        open(os.path.join(OUT, f), 'w').write(s)
        print(f, len(s) // 1024, 'KB')
