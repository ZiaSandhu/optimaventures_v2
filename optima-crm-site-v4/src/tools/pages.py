"""The inner pages of V3: one page per part and the mobile apps page, each opening on a real photo. Called by make_parts.py."""
import re
import source as S
import skyline as K
import v3home as V

PHOTO = {'lead-management': 'towers-pool', 'brokerage-platform': 'marina-yachts', 'property-management': 'villas-aerial', 'developer-platform': 'tower-cranes'}
KIND = {'lead-management': 'lead', 'brokerage-platform': 'brokerage', 'property-management': 'pm', 'developer-platform': 'dev'}
SFX = {'lead-management': 'lm', 'brokerage-platform': 'bp', 'property-management': 'pm', 'developer-platform': 'dp'}
EB = {'lead-management': 'Lead Management · for every real estate team',
      'brokerage-platform': 'Brokerage Platform · for brokerages',
      'property-management': 'Property Management · for property managers',
      'developer-platform': 'Developer Platform · for developers'}
H1 = {'lead-management': 'Every lead goes to <em>the right person.</em>',
      'brokerage-platform': 'List once and publish <em>to the portals.</em>',
      'property-management': 'Tenancies, Ejari and cheques <em>in one place.</em>',
      'developer-platform': 'Every unit, reservation and <em>payment plan.</em>'}
SCENE = {'lead-management': ('crm-leads-hd.webp', 'app-agent-inquiries.webp'),
         'brokerage-platform': ('crm-listings-hd.webp', 'crm-agent-phone-hd.webp'),
         'property-management': ('shots/pm-occupancy.webp', 'app-tenant-home.webp'),
         'developer-platform': ('crm-inventory-hd.webp', None)}
EVENTS = {
    'lead-management': [('lead', 'Bayut, Property Finder, Dubizzle', 'New portal lead', 'Assigned to an agent automatically'),
                        ('target', 'Facebook and Instagram', 'New lead ad', 'Straight into the CRM'),
                        ('bell', 'Follow up', 'Who to call next', "A reminder on the agent's phone"),
                        ('chart', "Manager's view", 'Contact rate', 'Leads not yet contacted, for every agent')],
}
PART_FAQ = {
    'lead-management': ['Which portals and lead sources does Optima CRM connect to?', 'How are leads assigned to agents?', 'Can managers see what each agent is doing?', 'Does it work on mobile?', 'Can you move our data from spreadsheets?'],
    'brokerage-platform': ['Which portals and lead sources does Optima CRM connect to?', 'Can we send sales offers and raise invoices?', 'Can managers see what each agent is doing?', 'Can we start with one part and add more later?', 'Can you move our data from spreadsheets?'],
    'property-management': ['Does it handle Ejari, cheques and renewals?', 'Does it track maintenance and cleaning?', 'Do owners and tenants get an app?', 'Can we start with one part and add more later?', 'Can you move our data from spreadsheets?'],
    'developer-platform': ['Does it work for off plan sales?', 'Can we start with one part and add more later?', 'Can you move our data from spreadsheets?', 'Who owns our data?', 'How is it priced?'],
}


def events(M, k):
    if k in EVENTS: return EVENTS[k]
    p = {'brokerage-platform': 'brokerage', 'property-management': 'pm', 'developer-platform': 'dev'}[k]
    return [e for x, _, _, e in [(a, b, c, d) for a, b, c, d in M.PERSONA] if x == p][0]


def cycle_cards(M, evs):
    return '<ul class="cyc" data-cycle aria-hidden="true">%s</ul>' % ''.join(
        '<li%s><span class="pc">%s<span><em>%s</em><b>%s</b><small>%s</small></span></span></li>' % (' class="on"' if i == 0 else '', M.ico(ic, 'pin-i'), em, b, sm)
        for i, (ic, em, b, sm) in enumerate(evs))


def scene(M, shot, phone, evs):
    ph = ''
    if phone:
        ph = '<div class="sc-ph%s">%s</div>' % (' framed' if phone.startswith('crm-') else '', M.img(phone, lazy=False))
    return ('<div class="scene" aria-hidden="true"><div class="sc-3d"><div class="sc-shot"><span class="bar"><i></i><i></i><i></i></span>%s</div>%s</div>%s</div>'
            % (M.img(shot, lazy=False), ph, cycle_cards(M, evs)))


def page_hero(M, eb, h1, lead, chips, module, scene_html, bg):
    return '''<section class="ph">
  <div class="ph-bg" aria-hidden="true">%s</div>
  <div class="ph-sh" aria-hidden="true"></div>
  <div class="wrap ph-g">
    <div class="ph-t">
      <p class="eb">%s</p>
      <h1>%s</h1>
      <p class="lead">%s</p>
      <div class="btns"><a class="btn pu" href="#contact"%s>Book a demo</a><a class="btn glass" href="https://wa.me/971508750960" target="_blank" rel="noopener">%sChat on WhatsApp</a></div>
      <ul class="chips">%s</ul>
    </div>
    %s
  </div>
</section>
''' % (V.photo(bg, lazy=False), eb, h1, lead, ' data-module="%s"' % module if module else '', M.WA_ICON, ''.join('<li>%s</li>' % c for c in chips), scene_html)


def path(M, d):
    steps = re.findall(r'<li><span class="fl-i"[^>]*><svg[^>]*><use href="#ni-([\w-]+)"/></svg></span><b>(.*?)</b><small>(.*?)</small></li>', d['fl'])
    li = ''.join('<li class="rv" style="--i:%d">%s<b>%s</b><small>%s</small></li>' % (i, M.ico(ic, 'pt-i'), b, sm) for i, (ic, b, sm) in enumerate(steps))
    return '''<section class="sec pt">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">How it works</p><h2 class="h2">%s</h2></div><p class="lead">%s</p></div>
    <ol class="pt-l" style="--n:%d">%s</ol>
  </div>
</section>
''' % (d['fl_title'], d['h'], len(steps), li)


def features(M, d):
    tiles = re.findall(r'<li tabindex="0">.*?<use href="#ni-([\w-]+)"/>.*?<b>(.*?)</b><span class="tip[^"]*">(.*?)</span></li>', d['inc'], re.S)
    li = ''.join('<li class="rv">%s<b>%s</b><span>%s</span></li>' % (M.ico(ic), b, t) for ic, b, t in tiles)
    return '''<section class="sec inc">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Inside %s</p><h2 class="h2">What %s <em>includes</em></h2></div><p class="lead">The screen your team works in, and everything that comes with it.</p></div>
    <div class="inc-fig">%s</div>
    <ul class="am-g inc-g">%s</ul>
  </div>
</section>
''' % (d['name'], d['name'], d['fig'], li)


# ---------- a picture of how each part works ----------
def lead_flow(M):
    src = ['Bayut', 'Property Finder', 'Dubizzle', 'Facebook and Instagram', 'WhatsApp', 'Website forms']
    n = len(src)
    paths = ''.join('<path d="M0 %s C 90 %s, 110 180, 200 180"/>' % ((i + 0.5) * 360 / n, (i + 0.5) * 360 / n) for i in range(n))
    return '''<section class="sec lf">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Where leads come from</p><h2 class="h2">Every source, <em>one list</em></h2></div><p class="lead">Leads from all of them arrive in one list and are assigned automatically.</p></div>
    <div class="lf-g rv">
      <ul class="lf-s">%s</ul>
      <svg class="lf-w" viewBox="0 0 200 360" preserveAspectRatio="none" aria-hidden="true">%s</svg>
      <div class="lf-c"><span class="lf-ic">%s</span><b>One list</b><small>Every lead in one place, with its source</small></div>
      <svg class="lf-w lf-w2" viewBox="0 0 120 360" preserveAspectRatio="none" aria-hidden="true"><path d="M0 180 C 60 180, 60 70, 120 70"/><path d="M0 180 H120"/><path d="M0 180 C 60 180, 60 290, 120 290"/></svg>
      <ul class="lf-a"><li>%s<span><b>By rotation</b><small>Assigned to an agent</small></span></li><li>%s<span><b>By performance</b><small>Assigned to an agent</small></span></li><li>%s<span><b>By area</b><small>Assigned to an agent</small></span></li></ul>
    </div>
  </div>
</section>
''' % (''.join('<li><span class="dot"></span>%s</li>' % x for x in src), paths, M.ico('inbox', 'ico'), M.ico('route', 'ico'), M.ico('chart', 'ico'), M.ico('pin', 'ico'))


def portals(M):
    rows = ''.join('<li data-st="%d"><b>%s</b><span class="pst"></span><small>Leads from this portal, counted for each listing</small></li>' % (i, p) for i, p in enumerate(['Bayut', 'Property Finder', 'Dubizzle']))
    return '''<section class="sec po">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Listings</p><h2 class="h2">One listing. <em>Three portals.</em></h2></div><p class="lead">List once, publish to Bayut, Property Finder and Dubizzle, and see the status on every portal: live, draft, ending or refused, with the reason a portal gives.</p></div>
    <div class="po-g rv">
      <div class="po-l"><div class="po-b">%s</div><div><b>One listing</b><small>Added once, with its photos and details</small></div></div>
      <svg class="lf-w" viewBox="0 0 160 300" preserveAspectRatio="none" aria-hidden="true"><path d="M0 150 C 80 150, 80 50, 160 50"/><path d="M0 150 H160"/><path d="M0 150 C 80 150, 80 250, 160 250"/></svg>
      <ul class="po-r" data-portals>%s</ul>
    </div>
  </div>
</section>
''' % (V.photo('living-room'), rows)


def tenancy(M):
    marks = [(0, 'lease', 'Contract approved', 'Ejari recorded with it', ''), (12, 'bell', 'Renewal reminder', 'Before the lease runs out', '')]
    cheques = [(0, 'ok', 'Cheque 1', 'Cleared'), (3, 'ok', 'Cheque 2', 'Cleared'), (6, 'bad', 'Cheque 3', 'Bounced, flagged'), (9, 'up', 'Cheque 4', 'Upcoming')]
    m = ''.join('<li class="tn-m %s" style="--m:%s">%s<b>%s</b><small>%s</small></li>' % (pos, mo, M.ico(ic, 'tn-i'), t, s) for mo, ic, t, s, pos in marks)
    c = ''.join('<li class="tn-c %s" style="--m:%s"><i></i><b>%s</b><small>%s</small></li>' % (st, mo, t, s) for mo, st, t, s in cheques)
    ticks = ''.join('<span style="--m:%d">%s</span>' % (i, 'Month %d' % i if i in (0, 3, 6, 9, 12) else '') for i in range(13))
    return '''<section class="sec tn">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">A year of a tenancy</p><h2 class="h2">From contract <em>to renewal</em></h2></div><p class="lead">Every post dated cheque is recorded against the contract, bounced cheques are flagged, and a reminder arrives before the lease runs out. Shown here with quarterly cheques.</p></div>
    <div class="tn-g rv" data-tenancy>
      <ul class="tn-ms">%s</ul>
      <div class="tn-bar"><span class="tn-fill"></span><span class="tn-now"></span></div>
      <div class="tn-t">%s</div>
      <ul class="tn-cs">%s</ul>
      <ul class="tn-k"><li class="ok"><i></i>Cleared</li><li class="up"><i></i>Upcoming</li><li class="bad"><i></i>Bounced, flagged</li></ul>
    </div>
  </div>
</section>
''' % (m, ticks, c)


def facade(M):
    floors, units = 8, 8
    rows = ''.join('<div class="fc-row"><span>Floor %d</span><div>%s</div></div>' % (f, ''.join('<i data-u></i>' for _ in range(units))) for f in range(floors, 0, -1))
    return '''<section class="sec fc">
  <div class="fc-bg" aria-hidden="true">%s</div>
  <div class="wrap fc-g">
    <div class="fc-tx">
      <p class="eb">Live availability</p>
      <h2 class="h2">Every unit, <em>floor by floor</em></h2>
      <p class="lead">Every unit in every project, with its price, scheme and status. Units held for a buyer show the date each hold expires, so your sales team and your brokers see the same picture.</p>
      <ul class="fc-k"><li class="a"><i></i>Available</li><li class="r"><i></i>Reserved, hold with an expiry date</li><li class="s"><i></i>Sold</li></ul>
    </div>
    <div class="fc-b rv" data-facade aria-hidden="true"><p class="fc-h">Project inventory<small>An example, not a real project</small></p>%s</div>
  </div>
</section>
''' % (V.photo('tower-cranes'), rows)


def others(M, k):
    li = ''
    for x in M.PARTS:
        if x == k: continue
        d = S.PARTS[x]
        li += ('<li class="rv"><a class="au-c sm" href="#%s" data-tilt><span class="au-ph">%s</span><span class="au-t"><small>%s</small><b>%s</b><span>%s</span><span class="go">See %s</span></span></a></li>'
               % (x, V.photo(PHOTO[x]), M.WHO[x], d['name'], d['h'], d['name']))
    return '''<section class="sec oth">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">The other parts</p><h2 class="h2">Start with one part. <em>Add more</em> when you are ready.</h2></div><p class="lead">Every part shares the same contacts, properties and users.</p></div>
    <ul class="au-g">%s</ul>
  </div>
</section>
''' % li


def part_page(M, k):
    d = S.PARTS[k]
    shot, phone = SCENE[k]
    out = page_hero(M, EB[k], H1[k], d['p'], M.KEY_FEATURES[k], d['name'], scene(M, shot, phone, events(M, k)), PHOTO[k])
    out += path(M, d)
    out += {'lead-management': lead_flow, 'brokerage-platform': portals, 'property-management': tenancy, 'developer-platform': facade}[k](M)
    out += features(M, d)
    if k == 'lead-management':
        out += '''<section class="sec sy">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Web and mobile</p><h2 class="h2">On the web and on <em>the agent's phone</em></h2></div><p class="lead">Agents have the Optima CRM app on iPhone and Android alongside the web system. <a class="go" href="#mobile-apps">See the mobile apps</a></p></div>
    <div class="sy-fig rv">%s</div>
  </div>
</section>
''' % S.CRM_BLOCK_HOME[len('<div class="sol-fig">'):-len('</div>')].replace('class="sol-pic sl rv"', 'class="sol-pic"')
    if k == 'property-management':
        out += '''<section class="sec ap pg-ap">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Owner and tenant apps</p><h2 class="h2">Owners and tenants <em>get an app too</em></h2></div><p class="lead">Owners see their payouts, statements and repairs. Tenants see their lease and cheques, pay by card and send maintenance requests. <a class="go" href="#mobile-apps">See the mobile apps</a></p></div>
    <div class="ap-g two">%s%s</div>
  </div>
</section>
''' % (S.APP['app-owners'].replace('<div class="app-st rv">', '<div class="app-st">'), S.APP['app-tenants'].replace('<div class="app-st rv">', '<div class="app-st">'))
    out += M.clients()
    out += M.faq(PART_FAQ[k], 'Questions about %s' % d['name'])
    out += others(M, k)
    return M.view(k, out, SFX[k])


APPS = [('app-agents', 'Lead Management', ['app-agent-inquiry.webp', 'app-agent-inquiries.webp', 'app-agent-match.webp'], 'towers-pool'),
        ('app-owners', 'Property Management', ['app-owner-unit.webp', 'app-owner-home.webp', 'app-owner-money.webp'], 'villas-aerial'),
        ('app-tenants', 'Property Management', ['app-tenant-payments.webp', 'app-tenant-home.webp', 'app-tenant-request.webp'], 'living-room')]


def apps_page(M):
    sc = '<div class="scene sc-apps" aria-hidden="true"><div class="sc-3d">%s</div>%s</div>' % (
        ''.join('<div class="sc-a a%d">%s</div>' % (i, M.img(s, lazy=False)) for i, s in enumerate(['app-owner-home.webp', 'app-agent-inquiries.webp', 'app-tenant-home.webp'])),
        cycle_cards(M, [('phone', 'Agent app', 'New inquiry', 'Call or WhatsApp in one tap'), ('check', 'Owner app', 'Repair waiting', "For the owner's decision"),
                        ('card', 'Tenant app', 'Rent paid by card', 'From the tenant app'), ('tool', 'Tenant app', 'Maintenance request', 'With visit times and progress')]))
    out = page_hero(M, 'Mobile apps · for agents, owners and tenants', 'An app for agents, <em>owners and tenants.</em>',
                    'The Optima CRM app for agents on iPhone and Android, and apps for your owners and tenants.', ['Agents', 'Owners', 'Tenants', 'iPhone', 'Android'], '', sc, 'living-room')
    for i, (aid, module, shots, kind) in enumerate(APPS):
        a = S.APP[aid]
        who = re.search(r'<p class="app-who">(.*?)</p>', a).group(1)
        h3 = re.search(r'<h3 class="ft-h">(.*?)</h3>', a).group(1)
        ul = re.search(r'<ul class="app-l">.*?</ul>', a).group(0)
        alts = dict(re.findall(r'src="assets/([^"]+)" alt="([^"]*)"', a))
        st = ''.join(M.img(s, alts.get(s, ''), cls='ph%d' % j) for j, s in enumerate(shots))
        out += '''<section class="sec ar%s" id="%s">
  <div class="wrap ar-g">
    <div class="ar-t"><p class="eb">%s</p><h2 class="h2">%s</h2>%s<div class="btns"><a class="btn pu" href="#contact" data-module="%s">Book a demo</a></div></div>
    <div class="ar-st rv"><div class="ar-b">%s</div>%s</div>
  </div>
</section>
''' % (' r' if i % 2 else '', aid, who, h3, ul, module, V.photo(kind), st)
    out += M.faq(['Does it work on mobile?', 'Do owners and tenants get an app?', 'Who owns our data?'], 'Questions about the apps')
    return M.view('mobile-apps', out, 'ma')


def all_pages(M):
    css = M.css('pages.css')  # the shared styles of the inner pages sit with the first of them
    return {
        '20_lead.html': css + part_page(M, 'lead-management'),
        '30_brokerage.html': part_page(M, 'brokerage-platform'),
        '40_property.html': part_page(M, 'property-management'),
        '50_developer.html': part_page(M, 'developer-platform'),
        '60_apps.html': apps_page(M),
    }
