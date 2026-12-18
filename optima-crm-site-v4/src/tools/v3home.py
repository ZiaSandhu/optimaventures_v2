"""V3 home page: real photos of the city, and scroll animation that tells the story of a deal.
Photos: Unsplash License (free for commercial use, no credit required); brand signs removed. See assets/photos/CREDITS.md."""
import source as S

PH = {  # photo, width, height
    'marina-golden': (2200, 1467), 'marina-night': (2000, 1333), 'marina-yachts': (2000, 1333), 'villas-aerial': (2000, 1500),
    'towers-pool': (2000, 1333), 'tower-cranes': (2000, 1333), 'living-room': (1600, 1066),
}


def photo(name, cls='', lazy=True, alt=''):
    w, h = PH[name]
    return '<img%s src="assets/photos/%s.webp" alt="%s" width="%d" height="%d"%s decoding="async">' % (
        ' class="%s"' % cls if cls else '', name, alt, w, h, ' loading="lazy"' if lazy else ' fetchpriority="high"')


def hero(M):
    who = ''.join('<button type="button" data-p="%s" aria-pressed="%s">%s</button>' % (p, 'true' if i == 0 else 'false', label) for i, (p, label, _, _) in enumerate(M.PERSONA))
    lines = ''.join('<p class="who-l" data-p="%s"%s>%s <a class="go" href="#%s">See %s</a></p>'
                    % (p, '' if i == 0 else ' hidden', S.PARTS[k]['p'], k, S.PARTS[k]['name']) for i, (p, _, k, _) in enumerate(M.PERSONA))
    cards = ''.join('<li class="lc" data-p="%s"><span class="pc">%s<span><em>%s</em><b>%s</b><small>%s</small></span></span></li>' % (p, M.ico(ic, 'pin-i'), em, b, sm)
                    for p, _, _, items in M.PERSONA for ic, em, b, sm in items)
    return '''<section class="hx" data-hx>
  <div class="hx-ph" aria-hidden="true">%s</div>
  <div class="hx-sh" aria-hidden="true"></div>
  <div class="wrap hx-g">
    <div class="hx-t">
      <p class="eb">Real estate CRM for the UAE and the GCC</p>
      <h1>Built for the way <em>real estate</em> works in the UAE.</h1>
      <p class="lead">One real estate CRM for brokerages, property managers and developers. Portal leads, listings, deals, tenancies, cheques and off plan sales in one place.</p>
      <div class="who" role="group" aria-label="Show Optima CRM for"><span>Show me Optima CRM for</span>%s</div>
      <div class="who-ls" aria-live="polite">%s</div>
      <div class="btns"><a class="btn pu" href="#contact">Book a demo</a><a class="btn glass" href="https://wa.me/971508750960" target="_blank" rel="noopener">%sChat on WhatsApp</a></div>
    </div>
    <ul class="lcs" data-p="brokerage" aria-hidden="true">%s</ul>
  </div>
  <p class="hx-down" aria-hidden="true"><span></span>Scroll to follow a deal</p>
</section>
''' % (photo('marina-golden', lazy=False), who, lines, M.WA_ICON, cards)


# the story of one deal, scene by scene; every step is a part of Optima CRM that is live today
STORY = [
    ('towers-pool', 'lead', 'Lead arrives', 'A new lead, from wherever it came', 'From a portal, a Facebook or Instagram ad, WhatsApp or your website. Every lead lands in one list, with its source.',
     ('lead', 'Bayut', 'New portal lead', 'In the list, with its source')),
    ('towers-pool', 'route', 'Assigned', 'Straight to the right agent', 'Assigned to an agent by rotation, performance or area the moment it arrives, with no forwarding by hand.',
     ('route', 'Lead Management', 'Assigned to an agent', 'By rotation, performance or area')),
    ('marina-yachts', 'bell', 'Follow up', 'The agent knows who to call next', "Follow up reminders on the agent's phone. Call, WhatsApp or send a saved reply in one tap.",
     ('bell', 'Agent app', 'Follow up reminder', 'Who to call next')),
    ('living-room', 'cal', 'Meeting', 'The viewing goes in the calendar', "Meetings and tasks for every agent in one calendar, with the client's requirements matched to properties.",
     ('cal', 'Calendar', 'Meeting booked', "In the agent's calendar")),
    ('living-room', 'doc', 'Sales offer', 'The offer goes out from the system', 'Digital sales offers sent to the client from Optima CRM, and the deal tracked through the pipeline.',
     ('doc', 'Sales offer', 'Offer sent', 'To the client from the system')),
    ('marina-night', 'check', 'Deal closed', 'Closed, and your managers see it', 'Every deal and its stage, for each agent, with live figures on the dashboard for the whole company or one agent.',
     ('check', 'Pipeline', 'Deal closed', 'Tracked through the pipeline')),
    ('marina-night', 'coin', 'Commission', 'Invoiced and followed to payment', 'Invoices, payments and commissions are followed through to payment, so nobody works them out by hand.',
     ('coin', 'Finance', 'Commission invoiced', 'Tracked to payment')),
]


def story(M):
    bgs = []
    for name in dict.fromkeys(s[0] for s in STORY):
        bgs.append('<div class="sb" data-bg="%s">%s</div>' % (name, photo(name)))
    steps = ''.join('<li data-i="%d">%s<span>%s</span></li>' % (i, M.ico(ic, 'si'), t) for i, (_, ic, t, _, _, _) in enumerate(STORY))
    texts = ''.join('<div class="stx" data-i="%d"><p class="eb">%s</p><h2>%s</h2><p>%s</p></div>' % (i, t, h, p) for i, (_, _, t, h, p, _) in enumerate(STORY))
    cards = ''.join('<div class="sc3" data-i="%d"><span class="pc">%s<span><em>%s</em><b>%s</b><small>%s</small></span></span></div>' % (i, M.ico(c[0], 'pin-i'), c[1], c[2], c[3])
                    for i, (_, _, _, _, _, c) in enumerate(STORY))
    bg_of = ','.join('"%s"' % s[0] for s in STORY)
    return '''<section class="st" data-story data-bgs='[%s]' style="--n:%d" aria-label="Follow one deal through Optima CRM">
  <div class="st-stage">
    <div class="st-bgs" aria-hidden="true">%s</div>
    <div class="st-sh" aria-hidden="true"></div>
    <div class="wrap st-g">
      <div class="st-l">
        <p class="st-k">One deal, from first message to commission</p>
        <div class="stxs">%s</div>
        <ol class="st-r" aria-hidden="true">%s</ol>
      </div>
      <div class="st-3d" aria-hidden="true">
        <div class="d3">
          <div class="d3-web"><span class="bar"><i></i><i></i><i></i></span>%s</div>
          <div class="d3-ph">%s</div>
          <div class="d3-cards">%s</div>
          <div class="d3-done"><span>Deal closed</span></div>
        </div>
      </div>
    </div>
  </div>
</section>
''' % (bg_of, len(STORY), ''.join(bgs), texts, steps, M.img('crm-pipeline-hd.webp', 'Optima CRM pipeline', cls='d3-a') + M.img('crm-leads-hd.webp', '', cls='d3-b'),
       M.img('app-agent-inquiries.webp', ''), cards)


AUD = [
    ('brokerage-platform', 'marina-yachts', 'For brokerages'),
    ('property-management', 'villas-aerial', 'For property managers'),
    ('developer-platform', 'tower-cranes', 'For developers'),
]


def audiences(M):
    cards = ''
    for k, ph, who in AUD:
        d = S.PARTS[k]
        cards += ('<li class="rv"><a class="au-c" href="#%s" data-tilt><span class="au-ph">%s</span><span class="au-t"><small>%s</small><b>%s</b><span>%s</span>'
                  '<ul class="chips">%s</ul><span class="go">See %s</span></span></a></li>'
                  % (k, photo(ph), who, d['name'], d['h'], ''.join('<li>%s</li>' % c for c in M.KEY_FEATURES[k][:4]), d['name']))
    d = S.PARTS['lead-management']
    lm = ('<a class="au-lm rv" href="#lead-management"><span class="au-ph">%s</span><span class="au-t"><small>Every team</small><b>%s</b><span>%s</span>'
          '<ul class="chips">%s</ul><span class="go">See Lead Management</span></span></a>'
          % (photo('towers-pool'), d['name'], d['h'], ''.join('<li>%s</li>' % c for c in M.KEY_FEATURES['lead-management'])))
    return '''<section class="sec au">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Built for your side of real estate</p><h2 class="h2">Start with your part. <em>Add more</em> when you are ready.</h2></div><p class="lead">Lead Management, Brokerage Platform, Property Management and Developer Platform share the same contacts, properties and users.</p></div>
    <ul class="au-g">%s</ul>
    %s
  </div>
</section>
''' % (cards, lm)


def gallery(M):
    panels = ''
    for k in M.PARTS:
        d = S.PARTS[k]
        img = d['img']
        panels += '''<article class="gx-p">
        <div class="gx-t"><p class="eb">%s</p><h3>%s</h3><p>%s</p><a class="go" href="#%s">See %s</a></div>
        <div class="gx-s"><span class="bar"><i></i><i></i><i></i></span>%s</div>
      </article>''' % (M.WHO[k], d['h'], d['p'], k, d['name'], M.img(img, 'Optima CRM %s screen' % d['name']))
    return '''<section class="gx" data-gx>
  <div class="gx-stage">
    <div class="wrap gx-h"><p class="eb">Inside Optima CRM</p><h2 class="h2">The screens your team <em>works in</em></h2></div>
    <div class="gx-track">%s</div>
    <div class="wrap gx-bar" aria-hidden="true"><span></span></div>
  </div>
</section>
''' % panels


def apps3(M):
    cards = ''.join(S.APP[k].replace('<div class="app-st rv">', '<div class="app-st">') for k in ['app-agents', 'app-owners', 'app-tenants'])
    return '''<section class="ap3">
  <div class="ap3-ph" aria-hidden="true">%s</div>
  <div class="wrap ap3-in">
    <div class="sec-h"><div><p class="eb">Mobile apps</p><h2 class="h2">An app for agents, <em>owners</em> and <em>tenants</em></h2></div><p class="lead">The agent app on iPhone and Android, and apps for your owners and tenants. <a class="go" href="#mobile-apps">See the mobile apps</a></p></div>
    <div class="ap3-ph3" data-float aria-hidden="true">%s%s%s</div>
    <div class="ap-g">%s</div>
  </div>
</section>
''' % (photo('living-room'), M.img('app-owner-home.webp', '', cls='f1'), M.img('app-agent-inquiries.webp', '', cls='f2'), M.img('app-tenant-home.webp', '', cls='f3'), cards)


def home(M):
    out = hero(M) + M.marquee() + story(M) + audiences(M) + gallery(M) + apps3(M) + M.amenities() + M.clients() + M.moving_in()
    out += M.faq(list(S.FAQ_BY_Q), 'Questions about Optima CRM', sid='faq')
    return M.view('home', out, 'h')
