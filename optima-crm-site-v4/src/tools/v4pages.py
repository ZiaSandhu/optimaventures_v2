"""V4: the home page (the building) and the part pages (sound familiar?, then hand to hand). Called by make_parts.py."""
import json, os, re
import source as S
import v3home as V
import pages as P3
import building, desks, scenes

HERE = os.path.dirname(os.path.abspath(__file__))
TQ = {t['client']: t for t in json.load(open(os.path.join(HERE, '..', 'testimonials.json')))}


def over(section_html):
    """The first section of a page holds the header inside its photo."""
    return re.sub(r'^(<section class="(?:hx|ph)")', r'\1 data-over', section_html, count=1)


def video():
    t = TQ['alsayab']
    return '''<section class="sec ov">
  <div class="wrap ov-g">
    <div class="rv"><video controls preload="none" playsinline poster="assets/video/ola-poster.webp" aria-label="Ola R Abbas of Al Sayab Real Estate talks about Optima CRM"><source src="assets/video/ola-testimonial.mp4" type="video/mp4"></video></div>
    <div>
      <p class="eb">From our clients</p>
      <h2 class="h2">Hear it from <em>an agent</em></h2>
      <blockquote>“%s”</blockquote>
      <cite><b>%s</b>, %s</cite>
    </div>
  </div>
</section>
''' % (t['quote'], t['name'], t['role'])


def clients(M):
    """Client logos and the clients' own words (Maricar, Rogier van den Brand, Frank Driessens). Ola speaks in her video."""
    return ('<section class="sec cl">\n  <div class="wrap">\n    <div class="sec-h"><div><p class="eb">Our clients</p><h2 class="h2">Real estate companies that run on Optima CRM</h2></div>'
            '<p class="lead">Brokerages and agencies in Dubai, Sharjah and Ajman.</p></div>\n    {{CLIENTS}}\n    {{TESTIMONIALS}}\n  </div>\n</section>\n')


DOOR_WHO = {'lead-management': 'For every real estate team', 'brokerage-platform': 'For brokerages',
            'property-management': 'For property managers', 'developer-platform': 'For developers'}


def doors(M):
    """Four tall photographs, one per platform: signposts to the platform pages, where the detail is (Ali, 17 Dec 2026)."""
    order = ['lead-management', 'brokerage-platform', 'property-management', 'developer-platform']
    li = ''
    for i, k in enumerate(order):
        d = S.PARTS[k]
        li += '''<li class="dr%s" data-i="%d">
      <div class="dr-ph">%s</div>
      <button type="button" class="dr-tab" aria-expanded="%s" aria-controls="dr-%s"><small>%s</small><b>%s</b></button>
      <div class="dr-in" id="dr-%s">
        <p class="eb">%s</p>
        <h3>%s</h3>
        <a class="btn pu" href="#%s">See %s</a>
      </div>
      <i class="dr-bar"></i>
    </li>
''' % (' on' if i == 0 else '', i, V.photo(P3.PHOTO[k]), 'true' if i == 0 else 'false', k, DOOR_WHO[k], d['name'], k,
           DOOR_WHO[k], building.PANEL_H[k], k, d['name'])
    return '''<section class="sec drs" aria-labelledby="drH">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Inside Optima CRM</p><h2 class="h2" id="drH">Choose <em>your platform</em></h2></div>
    <p class="lead">Lead Management, Brokerage Platform, Property Management and Developer Platform, each built for its own kind of real estate work. Open the one that is yours.</p></div>
  </div>
  <div class="wrap dr-w"><ul class="dr-l" data-doors>%s</ul></div>
</section>
''' % li


def hero(M):
    """Home hero (Ali, 17 Dec 2026): Ask Optima is the message. The four kinds of business are not repeated here,
    because the doors further down already show them. On the photo, Ask Optima's work across the four parts."""
    cards = ''.join('<li class="lc" data-p="ai"><span class="pc">%s<span><em>%s</em><b>%s</b><small>%s</small></span></span></li>'
                    % (M.ico(ic, 'pin-i'), em, b, sm) for ic, em, b, sm in B.AI_HOME['cards'])
    return over('''<section class="hx" data-hx>
  <div class="hx-ph" aria-hidden="true">%s</div>
  <div class="hx-sh" aria-hidden="true"></div>
  <div class="wrap hx-g">
    <div class="hx-t">
      <p class="eb">%s</p>
      <h1>%s</h1>
      <p class="lead">%s</p>
      <div class="btns"><a class="btn pu" href="#contact">Book a demo</a><a class="btn glass" href="https://wa.me/971508750960" target="_blank" rel="noopener">%sChat on WhatsApp</a></div>
      <a class="go hx-go" href="#ai">See what you can ask it</a>
    </div>
    <ul class="lcs" data-p="ai" aria-hidden="true">%s</ul>
  </div>
  <p class="hx-down" aria-hidden="true"><span></span>Scroll to see more</p>
</section>
''' % (V.photo('marina-golden', lazy=False), B.AI_HOME['eb'], B.AI_HOME['h1'], B.AI_HOME['hero'], M.WA_ICON, cards))


def home(M):
    out = hero(M) + ai(M) + M.marquee() + doors(M) + video() + clients(M) + apps_home(M) + M.moving_in()
    out += M.faq(B.HOME_FAQ, 'Questions about Optima CRM', sid='faq')
    return M.view('home', out, 'h')


HH = {
    'lead-management': ('From a Facebook form <em>to a follow up</em>', 'Follow one lead from the buyer’s phone to your sales manager. Press a step to jump to it.'),
    'brokerage-platform': ('From one listing <em>to the commission</em>', 'Follow one deal through your agent, your team leader and finance. Press a step to jump to it.'),
    'property-management': ('From the owner’s agreement <em>to a fixed AC</em>', 'Follow one apartment through the owner, your office, the tenant and a technician. Press a step to jump to it.'),
    'developer-platform': ('From a broker’s visit <em>to the last instalment</em>', 'Follow one unit from the sales gallery to finance. Press a step to jump to it.'),
}


# ---------- No screens, no interface (Ali, 16 Dec 2026): benefits in words, people and photos ----------
import benefits as B
S.FAQ_BY_Q.setdefault(B.AI_FAQ_Q, B.AI_FAQ)


def scene_ns(M, evs):
    """The hero's right side: the part's moments as cards on the photo, one lit at a time. No screen."""
    return '<div class="scene ns" aria-hidden="true">%s</div>' % P3.cycle_cards(M, evs)


def no_shots(html):
    """An app card without its phone screens."""
    return re.sub(r'<div class="app-st[^"]*">.*?</div>', '', html, flags=re.S)


APP_ICON = {'app-agents': 'phone', 'app-owners': 'key', 'app-tenants': 'home'}


def app_card(aid, M):
    h = no_shots(S.APP[aid])
    return h.replace('<p class="app-who">', '%s<p class="app-who">' % M.ico(APP_ICON[aid], 'ico app-i'), 1)


def pm_inventory(M):
    li = ''.join('<li class="rv">%s<b>%s</b><span>%s</span></li>' % (M.ico(ic), n, t) for ic, n, t in B.PM_INV)
    return """<section class="sec lx" aria-labelledby="lxH">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Project Inventory</p><h2 class="h2" id="lxH">Every building and unit <em>at a glance</em></h2></div>
    <p class="lead">Your towers, villas and townhouses on one page, unit by unit. Change what you look at, and the same page answers a different question.</p></div>
    <ul class="lx-l">%s</ul>
    <p class="lx-n">See it with your own buildings in a demo.</p>
  </div>
</section>
""" % li


def ai_chip(M, h, target, text):
    """A link to the AI section, under the hero's buttons."""
    chip = ('<a class="ai-chip" href="#%s">%s<span><b>AI built in.</b> %s</span>%s</a>'
            % (target, M.ico('chat', 'ico'), text, M.ico('arrow', 'ico ar')))
    return re.sub(r'(<div class="btns">.*?</div>)', lambda m: m.group(1) + '\n      ' + chip, h, count=1, flags=re.S)


def ai_panel(M, d):
    """What you can ask it to do, what you can ask it for, and an example conversation."""
    job = lambda ic, n, t, tag='': '<li>%s<span><b>%s%s</b><q>%s</q></span></li>' % (M.ico(ic), n, '<i>%s</i>' % tag if tag else '', t)
    chat = ''
    for i, (who, t, ask) in enumerate(d['chat']):
        chat += '<li class="%s"><small>%s%s</small><span>%s</span></li>' % (
            'me' if who == 'you' else 'bot', 'You' if who == 'you' else 'Ask Optima', '<em>Asks first</em>' if ask else '', t)
    return ('<div class="ai-g2"><div class="ai-jobs">'
            '<h3 class="ai-jh">Ask it to do the work</h3><ul class="ai-j">%s</ul>'
            '<h3 class="ai-jh">Ask it for the report</h3><ul class="ai-j">%s</ul></div>'
            '<div class="ai-c"><p>For example</p><ul>%s</ul></div></div>'
            % (''.join(job(*x) for x in d['do']), ''.join(job(*x) for x in d['report']), chat))


def ai(M, k='home'):
    """Ask Optima: run Optima CRM by talking to it. The main selling point, straight after the hero (Ali, 17 Dec 2026)."""
    pts = ''.join('<li>%s<b>%s</b><span>%s</span></li>' % (M.ico(ic), n, t) for ic, n, t in B.AI_POINTS)
    if k == 'home':
        d, sid = B.AI_HOME, 'ai'
    else:
        d, sid = B.AI_PART[k], 'ai-' + k
    body = '<div class="ai-pn">%s</div>' % ai_panel(M, d)
    return """<section class="sec ai" id="%s" aria-labelledby="aiH">
  <div class="wrap">
    <div class="ai-h">
      <div><p class="eb">Ask Optima · AI built in</p><h2 class="h2" id="aiH">%s</h2></div>
      <div><p class="lead">%s</p><p class="ai-hl">This is a headless CRM: the work gets done without clicking through screens and forms.</p></div>
    </div>
    %s
    <ul class="ai-p">%s</ul>
  </div>
</section>
""" % (sid, d['h2'], d['lead'], body, pts)


def features(M, d, k):
    li = ''
    for ic, head, line, inc in B.MAIN[k]:
        li += ('<li class="rv"><article class="bn">%s<h3>%s</h3><p>%s</p><p class="bn-i"><small>Includes</small>%s</p></article></li>'
               % (M.ico(ic), head, line, ''.join('<span>%s</span>' % x for x in inc)))
    return """<section class="sec inc">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Inside %s</p><h2 class="h2">What %s <em>does for you</em></h2></div><p class="lead">The main features, and what they change for your team. The full tour comes with your demo.</p></div>
    <ul class="bn-g">%s</ul>
    <div class="fk-cta rv"><p>See all of %s in a demo built around your own business.</p><a class="btn pu" href="#contact" data-module="%s">Book a demo</a></div>
  </div>
</section>
""" % (d['name'], d['name'], li, d['name'], d['name'])


def part_page(M, k):
    d = S.PARTS[k]
    evs = [B.AI_PART[k]['event']] + list(P3.events(M, k))
    out = over(P3.page_hero(M, P3.EB[k], P3.H1[k], d['p'], M.KEY_FEATURES[k], d['name'], scene_ns(M, evs), P3.PHOTO[k]))
    out = ai_chip(M, out, 'ai-' + k, B.AI_PART[k]['chip'])
    out += ai(M, k)   # the main selling point, straight after the hero
    out += desks.section(k)
    if k == 'property-management':
        out += pm_inventory(M)
    out += scenes.section(k, *HH[k])
    out += video()
    out += features(M, d, k)
    if k == 'property-management':
        out += """<section class="sec ap pg-ap">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Owner and tenant apps</p><h2 class="h2">Owners and tenants <em>get an app too</em></h2></div><p class="lead">Owners see their payouts, statements and repairs. Tenants see their lease and cheques, pay by card and send maintenance requests. <a class="go" href="#mobile-apps">See the mobile apps</a></p></div>
    <div class="ap-g two">%s%s</div>
  </div>
</section>
""" % (app_card('app-owners', M), app_card('app-tenants', M))
    out += clients(M)
    qs = list(P3.PART_FAQ[k])
    out += M.faq(qs[:1] + [B.AI_FAQ_Q] + qs[1:], 'Questions about %s' % d['name'])
    out += P3.others(M, k)
    return M.view(k, out, P3.SFX[k])


def apps_home(M):
    cards = ''.join(app_card(k, M) for k in ['app-agents', 'app-owners', 'app-tenants'])
    return """<section class="ap3">
  <div class="ap3-ph" aria-hidden="true">%s</div>
  <div class="wrap ap3-in">
    <div class="sec-h"><div><p class="eb">Mobile apps</p><h2 class="h2">An app for agents, <em>owners</em> and <em>tenants</em></h2></div><p class="lead">The agent app on iPhone and Android, and apps for your owners and tenants. <a class="go" href="#mobile-apps">See the mobile apps</a></p></div>
    <div class="ap-g">%s</div>
  </div>
</section>
""" % (V.photo('living-room'), cards)


def apps_page(M):
    sc = scene_ns(M, [('phone', 'Agent app', 'New inquiry', 'Call or WhatsApp in one tap'), ('check', 'Owner app', 'Repair waiting', "For the owner's decision"),
                      ('card', 'Tenant app', 'Rent paid by card', 'From the tenant app'), ('tool', 'Tenant app', 'Maintenance request', 'With visit times and progress')])
    out = over(P3.page_hero(M, 'Mobile apps · for agents, owners and tenants', 'An app for agents, <em>owners and tenants.</em>',
                            'The Optima CRM app for agents on iPhone and Android, and apps for your owners and tenants.', ['Agents', 'Owners', 'Tenants', 'iPhone', 'Android'], '', sc, 'living-room'))
    for i, (aid, module, _shots, kind) in enumerate(P3.APPS):
        a = S.APP[aid]
        who = re.search(r'<p class="app-who">(.*?)</p>', a).group(1)
        h3 = re.search(r'<h3 class="ft-h">(.*?)</h3>', a).group(1)
        ul = re.search(r'<ul class="app-l">.*?</ul>', a).group(0)
        out += """<section class="sec ar%s" id="%s">
  <div class="wrap ar-g">
    <div class="ar-t"><p class="eb">%s</p><h2 class="h2">%s</h2>%s<div class="btns"><a class="btn pu" href="#contact" data-module="%s">Book a demo</a></div></div>
    <div class="ar-st ar-ph rv"><div class="ar-b">%s</div><span class="ar-i">%s</span></div>
  </div>
</section>
""" % (' r' if i % 2 else '', aid, who, h3, ul, module, V.photo(kind), M.ico(APP_ICON[aid], 'ico'))
    out += M.faq(['Does it work on mobile?', 'Do owners and tenants get an app?', 'Who owns our data?'], 'Questions about the apps')
    return M.view('mobile-apps', out, 'ma')


def all_pages(M):
    css = M.css('pages.css')
    return {
        '20_lead.html': css + part_page(M, 'lead-management'),
        '30_brokerage.html': part_page(M, 'brokerage-platform'),
        '40_property.html': part_page(M, 'property-management'),
        '50_developer.html': part_page(M, 'developer-platform'),
        '60_apps.html': apps_page(M),
    }
