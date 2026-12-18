"""The home page of V4: one building, cut open. Each floor is one part of Optima CRM with its people at work.
You scroll to climb from the lobby to the top floor; pages.js moves the camera."""
import json
import people as P
import source as S
import desks

BW, BH = 1400, 1500
X0, X1 = 160, 1240          # the inside of the building
FLOORS = [  # key, floor letter, label, top of the floor, floor surface
    ('developer-platform', '3', 'Developers', 216, 500),
    ('property-management', '2', 'Property Management', 516, 800),
    ('brokerage-platform', '1', 'Brokerage', 816, 1100),
    ('lead-management', 'G', 'Lead Management', 1116, 1420),
]
SC = .78
FRAMES_M = [[100, 20, 1200, 1440], [400, 1110, 840, 330], [420, 810, 820, 310], [160, 510, 800, 310], [160, 210, 820, 310]]
FRAMES = [[40, 20, 1320, 1460], [150, 1100, 1100, 340], [150, 800, 1100, 320], [150, 500, 1100, 320], [150, 200, 1100, 320]]


def who(name, x, y, label='', k=None, cls='', **over):
    o = dict(P.CAST[name]); o.update(over)
    return P.person(o, x, y, k or name, SC, label, cls)


def chip2(x, y, w, a, b, delay=0):
    """A status chip that changes from a to b and back, on its own."""
    return ('<g class="c2 amb" style="--dl:%ss"><rect x="%d" y="%d" width="%d" height="20" rx="10"/>'
            '<text class="ca" x="%s" y="%d" text-anchor="middle">%s</text><text class="cb" x="%s" y="%d" text-anchor="middle">%s</text></g>'
            % (delay, x, y, w, x + w / 2, y + 14, a, x + w / 2, y + 14, b))


def flyer(inner, ax, ay, bx, by, dur, delay):
    return ('<g class="bf amb" style="--ax:%dpx;--ay:%dpx;--bx:%dpx;--by:%dpx;animation-duration:%ss;animation-delay:%ss">%s</g>'
            % (ax, ay, bx, by, dur, delay, inner))


def card(t, w=None):
    w = w or int(len(t) * 6.9 + 36)
    return ('<rect x="%s" y="-14" width="%d" height="28" rx="9" fill="#fff" stroke="#5E35B1" stroke-width="1.5"/><circle cx="%s" cy="0" r="4" fill="#5E35B1"/>'
            '<text class="fc" x="%s" y="4">%s</text>' % (-w / 2, w, -w / 2 + 13, -w / 2 + 23, t))


COIN = ('<circle r="12" fill="#E0A43B"/><circle r="8" fill="none" stroke="#F6D9A1" stroke-width="2"/>'
        '<text y="4" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">AED</text>')


def windows(y0, xs, w=150, h=120):
    return ''.join('<rect x="%d" y="%d" width="%d" height="%d"/>' % (x, y0 + 52, w, h) for x in xs)


def floor_shell(i, key, letter, label, y0, y1, wall):
    return ('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (X0, y0, X1 - X0, y1 - y0, wall)
            + '<g class="plq"><rect x="%d" y="%d" width="%d" height="30" rx="15" fill="#fff"/><circle cx="%d" cy="%d" r="11" fill="#5E35B1"/>'
              '<text class="pl1" x="%d" y="%d" text-anchor="middle">%s</text><text class="pl2" x="%d" y="%d">%s</text></g>'
            % (X0 + 14, y0 + 14, len(label) * 8 + 52, X0 + 30, y0 + 29, X0 + 30, y0 + 33, letter, X0 + 48, y0 + 34, label))


def screen(x, y, w, h, title):
    return ('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="#1A1B27"/><rect x="%d" y="%d" width="%d" height="%d" rx="6" fill="#fff"/>'
            '<rect x="%d" y="%d" width="%d" height="24" rx="6" fill="#5E35B1"/><rect x="%d" y="%d" width="%d" height="10" fill="#5E35B1"/>'
            '<text class="st-t" x="%d" y="%d">%s</text>'
            % (x, y, w, h, x + 6, y + 6, w - 12, h - 12, x + 6, y + 6, w - 12, x + 6, y + 20, w - 12, x + 18, y + 23, title))


def lobby(y0, y1):
    out = ''
    # glass entrance and the sources outside
    out += ('<rect x="%d" y="%d" width="130" height="%d" fill="#DCE8F0" opacity=".85"/><path d="M%d,%d V%d M%d,%d H%d" stroke="#B9C6D0" stroke-width="5"/>'
            % (X0, y0 + 70, y1 - y0 - 70, X0 + 65, y0 + 70, y1, X0, y0 + 70, X0 + 130))
    for i, t in enumerate(['Facebook', 'Portals', 'Website', 'Excel']):
        y = y0 + 110 + i * 46
        out += ('<g class="bsrc"><rect x="6" y="%d" width="118" height="30" rx="15" fill="#fff" stroke="#CDBFEA"/><circle cx="24" cy="%d" r="5" fill="#5E35B1"/>'
                '<text x="36" y="%d">%s</text></g>' % (y, y + 15, y + 20, t))
        out += flyer(card(t + ' lead'), 70, y + 15, 560, y0 + 90 + i * 32, 5, i * 1.3)
    out += screen(420, y0 + 40, 360, 200, 'Leads, every source')
    rows = [('Sara K.', 'Facebook'), ('Ahmed R.', 'Portal'), ('Priya S.', 'Website'), ('Omar H.', 'Excel')]
    for i, (n, s) in enumerate(rows):
        y = y0 + 80 + i * 36
        out += '<rect x="434" y="%d" width="332" height="30" rx="6" fill="#FBF9F5"/><text class="sn" x="446" y="%d">%s</text>' % (y, y + 20, n)
        out += '<g class="chip" data-s="info"><rect x="540" y="%d" width="86" height="20" rx="10"/><text x="583" y="%d" text-anchor="middle">%s</text></g>' % (y + 5, y + 19, s)
        out += chip2(640, y + 5, 116, 'New', 'Assigned', i * 1.3)
    out += flyer(card('New lead for you'), 700, y0 + 120, 960, y1 - 128, 5, 2.4)
    out += ('<rect x="840" y="%d" width="240" height="14" rx="4" fill="#C2AD8E"/><rect x="850" y="%d" width="220" height="%d" fill="#D3C3AA"/>' % (y1 - 96, y1 - 82, 82))
    out += who('marketing', 330, y1, 'Marketing', 'b-mkt')
    out += who('agent', 960, y1 - 2, 'Agent', 'b-agent') + who('manager', 1150, y1, 'Sales manager', 'b-mgr')
    return out


def brokerage(y0, y1):
    out = ''
    out += ('<rect x="200" y="%d" width="200" height="150" rx="4" fill="#fff" stroke="#CDBDA4" stroke-width="4"/>'
            '<image href="assets/photos/living-room.webp" x="208" y="%d" width="184" height="96" preserveAspectRatio="xMidYMid slice"/>'
            '<text class="sn" x="212" y="%d">2 bed, Marina</text>' % (y0 + 56, y0 + 64, y0 + 182))
    for i, t in enumerate(['Bayut', 'Property Finder', 'Dubizzle']):
        out += chip2(200 + [0, 66, 178][i], y0 + 196, [60, 106, 76][i], t, 'Live', i * .9)
    out += '<ellipse cx="560" cy="%d" rx="90" ry="14" fill="#C2AD8E"/><rect x="552" y="%d" width="16" height="%d" fill="#B39C7B"/>' % (y1 - 92, y1 - 92, 92)
    out += who('agent', 470, y1, 'Agent', 'b-agent2') + who('buyer', 650, y1, 'Buyer', 'b-buyer')
    out += who('manager', 850, y1, 'Team leader', 'b-tl')
    out += ('<g class="tick amb"><circle cx="850" cy="%d" r="20" fill="#1F7A47"/><path d="M840,%d l7,7 l13,-14" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
            % (y1 - 236, y1 - 236, ))
    out += '<rect x="990" y="%d" width="210" height="12" rx="4" fill="#C2AD8E"/><rect x="1000" y="%d" width="190" height="80" fill="#D3C3AA"/>' % (y1 - 92, y1 - 80)
    out += who('finance', 1100, y1, 'Finance', 'b-fin')
    out += flyer(COIN, 1080, y1 - 140, 490, y1 - 140, 4.6, .8)
    out += flyer(card('Deal for approval'), 470, y1 - 150, 850, y1 - 190, 4.6, 2.6)
    return out


def pm(y0, y1):
    out = '<rect x="640" y="%d" width="12" height="%d" fill="#D8CBB5"/>' % (y0, y1 - y0)
    out += ('<rect x="190" y="%d" width="150" height="160" fill="#fff"/><image href="assets/photos/window.webp" x="194" y="%d" width="142" height="152" preserveAspectRatio="xMidYMid slice"/>'
            '<path d="M265,%d V%d" stroke="#fff" stroke-width="4"/>' % (y0 + 56, y0 + 60, y0 + 60, y0 + 212))
    out += ('<rect x="400" y="%d" width="130" height="40" rx="7" fill="#fff" stroke="#DED6C8"/><circle cx="516" cy="%d" r="3" fill="#7BC6A2"/>'
            '<g class="bdrip amb" fill="#6FA8DC"><path d="M430,%d q4,8 0,11 q-4,-3 0,-11Z"/><path d="M466,%d q4,8 0,11 q-4,-3 0,-11Z"/><path d="M500,%d q4,8 0,11 q-4,-3 0,-11Z"/></g>'
            '<g class="bcool amb" fill="none" stroke="#8EC5EA" stroke-width="3" stroke-linecap="round"><path d="M425,%d q9,7 0,14 q-9,7 0,14"/><path d="M465,%d q9,7 0,14 q-9,7 0,14"/><path d="M505,%d q9,7 0,14 q-9,7 0,14"/></g>'
            % (y0 + 76, y0 + 88, y0 + 124, y0 + 126, y0 + 124, y0 + 126, y0 + 126, y0 + 126))
    out += who('tenant', 300, y1, 'Tenant', 'b-ten') + who('tech', 470, y1, 'Technician', 'b-tech', cls='up')
    out += screen(690, y0 + 50, 250, 170, 'Rent cheques')
    for n, m in enumerate(['Jan', 'Apr', 'Jul', 'Oct']):
        x = 704 + n * 57
        out += ('<g class="bt amb b%d" style="--dl:%ss"><rect x="%d" y="%d" width="51" height="44" rx="6"/>'
                '<text class="m" x="%s" y="%d" text-anchor="middle">%s</text></g>' % (n, n * 1.1, x, y0 + 96, x + 25.5, y0 + 123, m))
    out += '<text class="sl" x="704" y="%d">Owner agreement</text>' % (y0 + 172)
    out += '<g class="chip" data-s="ok"><rect x="836" y="%d" width="92" height="20" rx="10"/><text x="882" y="%d" text-anchor="middle">Approved</text></g>' % (y0 + 158, y0 + 172)
    out += who('pm', 1000, y1, 'Property manager', 'b-pm') + who('owner', 1160, y1, 'Owner', 'b-own')
    out += flyer(card('Statement updated'), 900, y0 + 150, 1150, y1 - 128, 4.8, 1.5)
    return out


def developer(y0, y1):
    out = ('<rect x="250" y="%d" width="170" height="10" rx="3" fill="#C2AD8E"/><rect x="328" y="%d" width="14" height="%d" fill="#B39C7B"/>'
           '<path d="M266,%d v-60 h20 v60 M294,%d v-90 h26 v90 M328,%d v-50 h18 v50 M354,%d v-74 h16 v74 M378,%d v-40 h22 v40" fill="#D9CDEF" stroke="#B9A8D9"/>'
           % (y1 - 100, y1 - 90, 90, y1 - 100, y1 - 100, y1 - 100, y1 - 100, y1 - 100))
    out += who('broker', 200, y1, 'Broker', 'b-bro') + who('abaya', 480, y1, 'Buyer', 'b-buy2')
    out += screen(580, y0 + 40, 330, 210, 'Tower A, live')
    cells = ''
    for r in range(4):
        for c in range(8):
            n = r * 8 + c
            cls = 'sold' if n in (2, 9, 17, 27) else ('res' if n in (5, 22) else 'av')
            anim = ' amb uc' if n in (11, 14, 20, 29) else ''
            cells += '<rect class="u %s%s" style="--dl:%ss" x="%d" y="%d" width="32" height="22" rx="4"/>' % (cls, anim, (n % 5) * 1.2, 596 + c * 38, y0 + 78 + r * 28)
    out += cells
    for n, t in enumerate(['Booking', 'Instalment', 'Instalment', 'Handover']):
        x = 596 + n * 76
        out += chip2(x, y0 + 200, 70, t, 'Paid', n * 1.4)
    out += who('sales', 1000, y1, 'Sales', 'b-sales') + who('finance', 1150, y1, 'Finance', 'b-fin2')
    out += flyer(card('Reserved'), 480, y1 - 150, 760, y0 + 140, 4.6, .6)
    out += flyer(COIN, 1150, y1 - 140, 200, y1 - 140, 5, 2.8)
    return out


def roof():
    return ('<rect x="%d" y="150" width="%d" height="50" fill="#CDBDA4"/>' % (X0 - 20, X1 - X0 + 40)
            + '<rect x="420" y="40" width="560" height="92" rx="12" fill="#1A1B27"/><path d="M470,132 v18 M930,132 v18" stroke="#1A1B27" stroke-width="8"/>'
            + '<image href="assets/ocrm-mark.webp" x="446" y="56" width="60" height="60"/>'
            + '<text x="530" y="104" font-size="48" font-weight="600" fill="#fff" style="font-family:var(--serif)">Optima CRM</text>'
            + '<rect x="1010" y="104" width="120" height="46" rx="6" fill="#B9AC98"/><rect x="250" y="116" width="90" height="34" rx="6" fill="#B9AC98"/>')


def svg():
    WX = {'lead-management': [830, 1010], 'brokerage-platform': [560, 1060], 'property-management': [1040], 'developer-platform': [1060]}
    clips = ''.join('<clipPath id="bxwin%d">%s</clipPath>' % (i, windows(y0, WX[key])) for i, (key, _, _, y0, _) in enumerate(FLOORS))
    walls = {'developer-platform': '#F3EDF9', 'property-management': '#F8F1E6', 'brokerage-platform': '#F4F1EC', 'lead-management': '#EEF3F8'}
    body = {'developer-platform': developer, 'property-management': pm, 'brokerage-platform': brokerage, 'lead-management': lobby}
    out = ['<svg class="bx-svg" viewBox="%s" role="img" aria-label="A building cut open: Lead Management in the lobby, Brokerage on floor 1, Property Management on floor 2 and Developers on floor 3, with people at work on each floor">' % ' '.join(map(str, FRAMES[0]))]
    out.append('<defs>%s</defs>' % clips)
    out.append('<image href="assets/photos/marina-golden.webp" x="-500" y="-60" width="2400" height="1600" preserveAspectRatio="xMidYMid slice" opacity=".55"/>')
    out.append('<rect x="-500" y="1420" width="2400" height="60" fill="#DCD2C2"/><rect x="-500" y="1476" width="2400" height="8" fill="#B9AC98"/>'
               '<rect x="-500" y="1484" width="2400" height="140" fill="#77736D"/><path d="M-500,1554 H1900" stroke="#EDE6DA" stroke-width="6" stroke-dasharray="60 46"/>'
               '<rect x="-500" y="1624" width="2400" height="120" fill="#DCD2C2"/>')
    out.append('<rect x="%d" y="140" width="%d" height="1290" fill="#B9AC98"/>' % (X0 - 20, X1 - X0 + 40))
    out.append(roof())
    for key, letter, label, y0, y1 in FLOORS:
        out.append('<rect x="%d" y="%d" width="%d" height="16" fill="#B9AC98"/>' % (X0 - 20, y1, X1 - X0 + 40))
    for i, (key, letter, label, y0, y1) in enumerate(FLOORS):
        out.append('<g class="bx-f" data-i="%d">' % (4 - i))
        out.append(floor_shell(i, key, letter, label, y0, y1, walls[key]))
        out.append('<g clip-path="url(#bxwin%d)"><image href="assets/photos/marina-golden.webp" x="%d" y="%d" width="1500" height="1000" preserveAspectRatio="xMidYMid slice"/></g>' % (i, -50, y0 - 360 + i * 120))
        out.append(body[key](y0, y1))
        out.append('</g>')
    for x in (-80, 1480):
        out.append('<g transform="translate(%d,1424)"><path d="M-6,0 Q-2,-140 4,-260" stroke="#8A6E4E" stroke-width="12" fill="none"/>'
                   '<g fill="#5E7F4E"><path d="M4,-260 q-70,-10 -110,40 q60,-30 110,-40Z"/><path d="M4,-260 q70,-10 110,40 q-60,-30 -110,-40Z"/>'
                   '<path d="M4,-260 q-40,-50 -100,-50 q60,10 100,50Z"/><path d="M4,-260 q40,-50 100,-50 q-60,10 -100,50Z"/><path d="M4,-260 q0,-40 -10,-80 q20,40 10,80Z"/></g></g>' % x)
    out.append('</svg>')
    return ''.join(out)


TODAY = {k: v[0][0] for k, v in desks.LIST.items()}
PANEL_H = {'lead-management': 'Leads from every source, <em>in one list.</em>',
           'brokerage-platform': 'Listings, deals and <em>commission.</em>',
           'property-management': 'Rents, cheques, contracts <em>and repairs.</em>',
           'developer-platform': 'Units, reservations and <em>payment plans.</em>'}
FLOOR_NAME = {'lead-management': 'Ground floor', 'brokerage-platform': 'Floor 1', 'property-management': 'Floor 2', 'developer-platform': 'Floor 3'}


def section():
    order = ['lead-management', 'brokerage-platform', 'property-management', 'developer-platform']
    first = ('<div class="bx-p on"><p class="eb">Inside Optima CRM</p><h2 class="h2">One building, <em>four floors.</em></h2>'
             '<p class="lead">Lead Management, brokerage, property management and developer sales share one system: the same contacts, properties and users. Scroll to go up, floor by floor.</p>'
             '<div class="btns"><a class="btn pu" href="#contact">Book a demo</a></div></div>')
    panels = [first]
    for k in order:
        d = S.PARTS[k]
        li = ''.join('<li>%s</li>' % b for _, b in desks.LIST[k])
        panels.append('<div class="bx-p"><p class="eb">%s · %s</p><h2 class="h2">%s</h2><p class="today">Today: %s</p><ul>%s</ul>'
                      '<div class="btns"><a class="btn pu" href="#%s">See how it works</a></div></div>' % (FLOOR_NAME[k], d['name'], PANEL_H[k], TODAY[k], li, k))
    lift = '<button type="button" data-i="0" aria-label="The whole building">All</button>' + ''.join(
        '<button type="button" data-i="%d" aria-label="%s">%s</button>' % (i + 1, S.PARTS[k]['name'], ['G', '1', '2', '3'][i]) for i, k in enumerate(order))
    return '''<section class="bx" data-bx data-frames='%s' data-frames-m='%s' aria-label="Inside Optima CRM: one building, four floors">
  <div class="bx-st">
    %s
    <div class="bx-tx">%s</div>
    <div class="bx-lift" role="group" aria-label="Go to a floor">%s</div>
  </div>
</section>
''' % (json.dumps(FRAMES), json.dumps(FRAMES_M), svg(), ''.join(panels), lift)
