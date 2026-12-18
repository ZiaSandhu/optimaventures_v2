"""Drawings for the Features page: one picture for each part of Athleo.

They are drawn, never screenshots, so they show the idea of each part and not our screens.
Each picture is an SVG 600 x 460 that plays once when it scrolls into view:
  .pp  pops in      .dr  draws its line      .gr  grows from its centre
with --d as the delay. Text in the pictures is short labels only; the words for reading
and for search engines live in the page next to the picture.
"""
import math
from html import escape as E

INK, MUTED, BLUE, BLUE_T = '#0F172A', '#5B6B80', '#1D4ED8', '#E3ECFF'
LIME, GRASS, NAVY, PITCH = '#B5E655', '#1F9D55', '#0B1630', '#0B2B20'
AMBER, GREY, WHITE = '#F59E0B', '#94A3B8', '#FFFFFF'
SANS = 'font-family="Inter, system-ui, sans-serif"'
DISP = 'font-family="Outfit, Inter, system-ui, sans-serif"'


def T(x, y, s, size=14, w=600, fill=INK, anchor='start', disp=False, ls=0):
    return ('<text x="%s" y="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s" %s%s>%s</text>'
            % (x, y, size, w, fill, anchor, DISP if disp else SANS, ' letter-spacing="%s"' % ls if ls else '', E(s)))


def ic(name, x, y, s=24, color=BLUE, sw=1.8):
    return ('<use href="#i-%s" x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>'
            % (name, x, y, s, s, color, sw))


def rect(x, y, w, h, r=14, fill=WHITE, extra=''):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s/>' % (x, y, w, h, r, fill, extra)


def pop(inner, d):
    return '<g class="pp" style="--d:%.2fs">%s</g>' % (d, inner)


def line(d, d_delay, stroke=LIME, w=2.5, op=1, extra=''):
    return ('<path class="dr" pathLength="1" d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-opacity="%s" stroke-linecap="round" stroke-linejoin="round" style="--d:%.2fs"%s/>'
            % (d, stroke, w, op, d_delay, extra))


def chalk(kind):
    """The panel: night navy or pitch green, with faint pitch lines."""
    fill = NAVY if kind == 'navy' else PITCH
    s = 'stroke="#fff" stroke-opacity=".06" stroke-width="2" fill="none"'
    return ('<rect width="600" height="460" fill="%s"/>' % fill +
            '<g %s><rect x="18" y="18" width="564" height="424" rx="6"/><path d="M300 18v424"/><circle cx="300" cy="230" r="66"/>'
            '<rect x="18" y="140" width="76" height="180"/><rect x="506" y="140" width="76" height="180"/></g>' % s)


def svg(kind, label, body, bg=True):
    return ('<svg viewBox="0 0 600 460" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">%s%s</svg>'
            % (E(label), chalk(kind) if bg else '', body))


def badge(cx, cy, kind):
    """A small round status mark: tick, late, absent or excused."""
    col = {'ok': GRASS, 'late': AMBER, 'out': GREY, 'exc': BLUE}[kind]
    mark = {'ok': '<path d="m-4.5 .2 3 3 6-6.2" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
            'late': '<path d="M0-4.5V0l3 2" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/>',
            'out': '<path d="M-4 0h8" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>',
            'exc': '<text y="4.6" font-size="12" font-weight="700" fill="#fff" text-anchor="middle" %s>E</text>' % SANS}[kind]
    return '<g transform="translate(%s %s)"><circle r="11" fill="%s" stroke="%s" stroke-width="2.5"/>%s</g>' % (cx, cy, col, '#fff', mark)


# ---------------------------------------------------------------- fees: the month goes round
def fees(flow):
    cx, cy, R = 300, 232, 148
    icons = ['lead', 'coin', 'bell', 'card', 'check', 'chart']
    body = [line('M300 84 A148 148 0 1 1 299.9 84', .1, LIME, 2.5, .85)]
    for k in range(6):  # small arrow heads between the stops, going round
        a = math.radians(-60 + 60 * k)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        rot = math.degrees(a) + 90
        body.append(pop('<path d="M-5 -6 3 0 -5 6" transform="translate(%.1f %.1f) rotate(%.1f)" fill="none" stroke="%s" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>' % (x, y, rot, LIME), .9 + .12 * k))
    for k, (name, _) in enumerate(flow[:6]):
        a = math.radians(-90 + 60 * k)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        node = '<circle cx="%.1f" cy="%.1f" r="30" fill="#fff"/>' % (x, y) + ic(icons[k], x - 13, y - 13, 26)
        if k == 0:
            lab = T(x, y - 42, name, 14, 600, '#fff', 'middle')
        elif k == 3:
            lab = T(x, y + 52, name, 14, 600, '#fff', 'middle')
        elif k in (1, 2):
            lab = T(x + 40, y + 5, name, 14, 600, '#fff')
        else:
            lab = T(x - 40, y + 5, name, 14, 600, '#fff', 'end')
        body.append(pop(node + lab, .3 + .16 * k))
    centre = (rect(212, 186, 176, 92, 18) +
              '<circle cx="248" cy="232" r="20" fill="%s"/>' % LIME + ic('coin', 236, 220, 24, PITCH, 2) +
              T(278, 224, 'MONTHLY FEE', 10.5, 700, MUTED, ls=.8) + T(278, 248, 'Paid', 22, 700, INK, disp=True) +
              badge(352, 240, 'ok'))
    body.append(pop(centre, 1.35))
    return svg('navy', 'How fees go round each month: ' + ', '.join(n for n, _ in flow), ''.join(body))


# ---------------------------------------------------------------- schedules and broadcasts
def schedules(flow):
    b = []
    # the week
    cal = rect(28, 58, 300, 344, 18) + rect(28, 58, 300, 52, 18, BLUE_T) + rect(28, 92, 300, 18, 0, BLUE_T)
    cal += ic('cal', 44, 72, 22) + T(74, 89, 'This week', 15, 700)
    days = 'MTWTFSS'
    for i, d in enumerate(days):
        cal += T(54 + i * 40, 132, d, 12, 700, MUTED, 'middle')
    for r in range(3):
        cal += '<path d="M40 %d h276" stroke="#E2E8F0" stroke-width="1.5"/>' % (150 + r * 82)
    b.append(pop(cal, .05))
    blocks = [(0, 0, 'U10', BLUE), (1, 1, 'U12', GRASS), (2, 0, 'U14', BLUE), (3, 1, 'Swim', GRASS), (4, 2, 'U12', GRASS), (2, 2, 'U10', BLUE)]
    for k, (col, row, lab, c) in enumerate(blocks):
        x, y = 37 + col * 40, 160 + row * 82
        blk = rect(x, y, 34, 62, 8, c, ' fill-opacity=".14"') + rect(x, y, 4, 62, 2, c) + T(x + 19, y + 36, lab, 10.5, 700, c, 'middle')
        b.append(pop(blk, .25 + .08 * k))
    # Saturday moves: old place dashed, new place lime
    b.append(pop(rect(237, 160, 34, 62, 8, 'none', ' stroke="%s" stroke-width="1.6" stroke-dasharray="4 4"' % GREY), .8))
    b.append(pop(rect(237, 242, 34, 62, 8, LIME) + T(254, 278, 'U12', 10.5, 700, PITCH, 'middle'), 1.0))
    b.append(line('M254 224 v14', .95, INK, 2, .7, ' marker-end="url(#arw)"'))
    # the broadcast
    mega = '<circle cx="420" cy="146" r="36" fill="%s"/>' % LIME + ic('cast', 402, 128, 36, PITCH, 2)
    b.append(pop(mega, 1.2))
    for k, r in enumerate((56, 76, 96)):
        b.append(line('M%d %d A%d %d 0 0 1 %d %d' % (420 + r * .64, 146 - r * .77, r, r, 420 + r * .64, 146 + r * .77), 1.35 + .12 * k, LIME, 2, .55 - .12 * k))
    fam = [(548, 74), (566, 150), (548, 226)]
    for k, (x, y) in enumerate(fam):
        f = '<circle cx="%d" cy="%d" r="24" fill="#fff"/>' % (x, y) + ic('users', x - 12, y - 12, 24) + badge(x + 18, y - 17, 'ok')
        b.append(pop(f, 1.7 + .15 * k))
    msg = (rect(350, 296, 228, 106, 18) + ic('cast', 368, 314, 20) + T(396, 330, 'BROADCAST', 10.5, 700, BLUE, ls=.8) +
           T(368, 360, 'Saturday moved to pitch 2', 15, 700) + T(368, 384, 'Every family in the group', 13, 500, MUTED))
    b.append(pop(msg, 2.15))
    defs = '<defs><marker id="arw" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M1 1 9 5 1 9" fill="none" stroke="%s" stroke-width="2"/></marker></defs>' % INK
    return svg('pitch', 'Every session in one calendar, and one broadcast to every family when plans change', defs + ''.join(b))


# ---------------------------------------------------------------- attendance from the side of the pitch
def attendance(flow):
    s = 'stroke="#fff" stroke-opacity=".28" stroke-width="2.5" fill="none"'
    pitch = ('<rect width="600" height="460" fill="%s"/>' % PITCH +
             ''.join('<rect x="%d" y="0" width="60" height="460" fill="#fff" fill-opacity=".025"/>' % (60 * k) for k in range(0, 10, 2)) +
             '<g %s><rect x="40" y="40" width="520" height="380" rx="4"/><path d="M300 40v380"/><circle cx="300" cy="230" r="58"/>'
             '<rect x="40" y="130" width="70" height="200"/><rect x="490" y="130" width="70" height="200"/></g>' % s)
    b = [pitch]
    players = [(150, 120, 'ok'), (150, 230, 'ok'), (150, 340, 'late'), (240, 170, 'ok'), (240, 290, 'ok'),
               (330, 110, 'ok'), (330, 230, 'out'), (330, 350, 'ok'), (420, 170, 'ok'), (420, 290, 'exc'), (500, 230, 'ok')]
    for k, (x, y, st) in enumerate(players):
        b.append(pop('<circle cx="%d" cy="%d" r="17" fill="#fff"/>' % (x, y) + ic('users', x - 10, y - 10, 20, PITCH, 1.9), .1 + .04 * k))
        b.append(pop(badge(x + 14, y - 14, st), .7 + .11 * k))
    card = (rect(40, 24, 196, 64, 16) + '<circle cx="72" cy="56" r="18" fill="%s"/>' % LIME + ic('whistle', 61, 45, 22, PITCH, 2) +
            T(100, 50, 'TODAY', 10.5, 700, MUTED, ls=.8) + T(100, 72, 'Under 12 training', 15, 700))
    b.append(pop(card, .05))
    keys = [('ok', 'Present'), ('late', 'Late'), ('out', 'Absent'), ('exc', 'Excused')]
    leg = rect(112, 388, 376, 50, 25)
    for k, (st, n) in enumerate(keys):
        x = 136 + k * 92
        leg += badge(x, 413, st) + T(x + 17, 418, n, 13, 600)
    b.append(pop(leg, 2.0))
    return svg('pitch', 'A coach marks each player present, late, absent or excused from the side of the pitch', ''.join(b), bg=False)


# ---------------------------------------------------------------- progress, reviews and MVP awards
def progress(flow):
    cx, cy, R = 196, 236, 140
    pts = lambda rs: ' '.join('%.1f,%.1f' % (cx + r * R * math.cos(math.radians(-90 + 60 * k)), cy + r * R * math.sin(math.radians(-90 + 60 * k))) for k, r in enumerate(rs))
    web = '<g stroke="#fff" stroke-opacity=".16" stroke-width="1.5" fill="none">'
    for f in (.34, .67, 1):
        web += '<polygon points="%s"/>' % pts([f] * 6)
    for k in range(6):
        a = math.radians(-90 + 60 * k)
        web += '<path d="M%d %d L%.1f %.1f"/>' % (cx, cy, cx + R * math.cos(a), cy + R * math.sin(a))
    web += '</g>'
    b = [pop(web, .05)]
    b.append(pop('<polygon points="%s" fill="#fff" fill-opacity=".06" stroke="#fff" stroke-opacity=".45" stroke-width="2" stroke-dasharray="5 5"/>' % pts([.45, .5, .38, .52, .44, .4]), .3))
    now = [.78, .86, .64, .9, .72, .7]
    b.append('<g class="gr" style="--d:.7s"><polygon points="%s" fill="%s" fill-opacity=".32" stroke="%s" stroke-width="2.5" stroke-linejoin="round"/>%s</g>'
             % (pts(now), LIME, LIME, ''.join('<circle cx="%s" cy="%s" r="4.5" fill="%s"/>' % (p.split(',')[0], p.split(',')[1], LIME) for p in pts(now).split())))
    b.append(pop(T(cx, 432, 'Last review and this one', 12.5, 600, '#fff', 'middle'), 1.2))
    cards = [('pen', BLUE_T, BLUE, 'DEVELOPMENT REVIEW', 'Written by the coach'),
             ('star', LIME, PITCH, 'MVP AWARD', 'Families can see it'),
             ('spark', '#FFF1D6', '#B45309', 'APPRECIATION', 'Great effort today')]
    for k, (icn, bgc, col, lab, txt) in enumerate(cards):
        y = 92 + k * 96
        c = (rect(350, y, 230, 80, 18) + '<circle cx="384" cy="%d" r="20" fill="%s"/>' % (y + 40, bgc) + ic(icn, 372, y + 28, 24, col, 2) +
             T(414, y + 34, lab, 10, 700, MUTED, ls=.6) + T(414, y + 56, txt, 14, 700))
        b.append(pop(c, 1.3 + .22 * k))
    return svg('pitch', 'Coach ratings growing from one review to the next, with development reviews, MVP awards and appreciations', ''.join(b))


# ---------------------------------------------------------------- tournaments
def tournaments(flow):
    b = []
    chips = ''
    for k, (n, on) in enumerate((('U10', 0), ('U12', 1), ('U14', 0))):
        x = 40 + k * 76
        chips += rect(x, 30, 66, 32, 16, LIME if on else 'none', '' if on else ' stroke="#fff" stroke-opacity=".35" stroke-width="1.5"') + T(x + 33, 51, n, 13, 700, PITCH if on else '#fff', 'middle')
    b.append(pop(chips + T(282, 51, 'Categories', 13, 600, '#fff', 'start'), .05))
    teams = [(40, 92), (40, 152), (40, 232), (40, 292)]
    for k, (x, y) in enumerate(teams):
        b.append(pop(rect(x, y, 128, 40, 12) + ic('users', x + 12, y + 9, 22) + T(x + 44, y + 25, 'Team ' + 'ABCD'[k], 14, 700), .15 + .08 * k))
    br = [('M168 112 H200 V142 H226 M168 172 H200 V142', .6), ('M168 252 H200 V282 H226 M168 312 H200 V282', .7),
          ('M354 142 H384 V212 H410 M354 282 H384 V212', 1.15)]
    for d, dl in br:
        b.append(line(d, dl, LIME, 2.5, .8))
    for k, y in enumerate((122, 262)):
        b.append(pop(rect(226, y, 128, 40, 12) + T(290, y + 25, 'Semi final', 13.5, 700, INK, 'middle'), .95 + .1 * k))
    b.append(pop(rect(410, 192, 104, 40, 12) + T(462, 217, 'Final', 14, 700, INK, 'middle'), 1.45))
    b.append(pop('<circle cx="548" cy="212" r="26" fill="%s"/>' % LIME + ic('trophy', 534, 198, 28, PITCH, 2), 1.7))
    bad = [(40, 'check', GRASS, 'Consent given', 'In the app'), (318, 'coin', BLUE, 'Fee paid', 'In the app')]
    for k, (x, icn, col, a, s) in enumerate(bad):
        c = rect(x, 362, 242, 64, 18) + '<circle cx="%d" cy="394" r="18" fill="%s" fill-opacity=".14"/>' % (x + 32, col) + ic(icn, x + 20, 382, 24, col, 2) + T(x + 62, 390, a, 15, 700) + T(x + 62, 410, s, 12.5, 500, MUTED)
        b.append(pop(c, 1.9 + .15 * k))
    return svg('navy', 'A tournament by age category, from teams to semi finals to the final, with consent given and fees paid in the app', ''.join(b))


# ---------------------------------------------------------------- court booking
def courts(flow):
    b = []
    def court(x, y, label, half=False):
        g = rect(x, y, 240, 140, 10, '#1E40AF') + '<g stroke="#fff" stroke-opacity=".75" stroke-width="2" fill="none"><rect x="%d" y="%d" width="216" height="116" rx="2"/><path d="M%d %d v116"/><path d="M%d %d h60 M%d %d h60 M%d %d v20 M%d %d v20"/></g>' % (
            x + 12, y + 12, x + 120, y + 12, x + 12, y + 70, x + 168, y + 70, x + 72, y + 60, x + 168, y + 60)
        if half:
            g += rect(x + 120, y + 12, 108, 116, 2, LIME, ' fill-opacity=".9"') + T(x + 174, y + 76, 'Half court', 12.5, 700, PITCH, 'middle')
        g += T(x, y - 10, label, 13, 600, '#fff')
        return g
    b.append(pop(court(40, 52, 'Court 1'), .05))
    b.append(pop(court(320, 52, 'Court 2', True), .15))
    hrs = ['16:00', '17:00', '18:00', '19:00', '20:00', '21:00']
    grid = rect(40, 236, 520, 150, 18)
    for k, h in enumerate(hrs):
        grid += T(145 + k * 72, 260, h, 11, 600, MUTED, 'middle')
    grid += T(58, 296, 'Court 1', 12.5, 700) + T(58, 344, 'Court 2', 12.5, 700)
    b.append(pop(grid, .35))
    slots = [(0, 0, 'tr'), (1, 0, 'tr'), (2, 0, 'bk'), (3, 0, 'bk'), (4, 0, 'free'), (5, 0, 'bk'),
             (0, 1, 'free'), (1, 1, 'bk'), (2, 1, 'tr'), (3, 1, 'tr'), (4, 1, 'bk'), (5, 1, 'free')]
    for k, (c, r, kind) in enumerate(slots):
        x, y = 112 + c * 72, 276 + r * 48
        if kind == 'tr':
            s = rect(x, y, 66, 34, 9, GRASS, ' fill-opacity=".16"') + rect(x, y, 4, 34, 2, GRASS)
        elif kind == 'bk':
            s = rect(x, y, 66, 34, 9, BLUE) + ic('card', x + 22, y + 6, 22, '#fff', 1.8)
        else:
            s = rect(x, y, 66, 34, 9, 'none', ' stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="4 4"')
        b.append(pop(s, .6 + .07 * k))
    leg = ''
    for k, (kind, n) in enumerate((('tr', 'Training'), ('bk', 'Booked and paid'), ('free', 'Free'))):
        x = 40 + k * 150
        col = {'tr': GRASS, 'bk': BLUE, 'free': '#CBD5E1'}[kind]
        leg += rect(x, 404, 16, 16, 5, col if kind != 'free' else 'none', '' if kind != 'free' else ' stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="3 3"') + T(x + 24, 417, n, 13, 600, '#fff')
    b.append(pop(leg, 1.5))
    return svg('pitch', 'Two courts and a day of hourly slots: training next to bookings paid by card', ''.join(b))


# ---------------------------------------------------------------- promotions: places fill up
def promotions(flow):
    b = []
    offers = [('target', 'OFFER', 'New families welcome'), ('users', 'SIBLING DISCOUNT', 'For brothers and sisters'), ('link', 'ENROLLMENT LINK', 'Apply in one step')]
    for k, (icn, lab, txt) in enumerate(offers):
        y = 52 + k * 102
        tk = ('<path d="M40 %d h210 a14 14 0 0 1 14 14 v16 a10 10 0 0 0 0 20 v16 a14 14 0 0 1 -14 14 h-210 a14 14 0 0 1 -14 -14 v-16 a10 10 0 0 0 0 -20 v-16 a14 14 0 0 1 14 -14z" fill="#fff"/>' % y +
              '<path d="M70 %d v66" stroke="#E2E8F0" stroke-width="2" stroke-dasharray="4 4"/>' % (y + 8) +
              ic(icn, 38, y + 29, 22) + T(84, y + 34, lab, 10, 700, BLUE, ls=.6) + T(84, y + 56, txt, 14, 700))
        b.append(pop(tk, .1 + .18 * k))
    b.append(line('M282 205 L 330 205', .75, LIME, 3, .9, ' marker-end="url(#arl)"'))
    seats = rect(340, 52, 232, 340, 20)
    seats += ic('cal', 360, 72, 22) + T(390, 89, 'Saturday group', 15, 700) + T(360, 116, 'PLACES', 10.5, 700, MUTED, ls=.8)
    b.append(pop(seats, .05))
    k2 = 0
    for r in range(4):
        for c in range(4):
            x, y = 388 + c * 46, 160 + r * 52
            filled = (r * 4 + c) < 6
            if filled:
                b.append(pop('<circle cx="%d" cy="%d" r="17" fill="%s"/>' % (x, y, PITCH) + ic('users', x - 10, y - 10, 20, '#fff', 1.8), .2 + .03 * (r * 4 + c)))
            else:
                b.append(pop('<circle cx="%d" cy="%d" r="17" fill="none" stroke="#CBD5E1" stroke-width="1.6" stroke-dasharray="4 4"/>' % (x, y), .2))
                b.append(pop('<circle cx="%d" cy="%d" r="17" fill="%s"/>' % (x, y, LIME) + ic('users', x - 10, y - 10, 20, PITCH, 1.9), 1.1 + .1 * k2))
                k2 += 1
    b.append(pop(T(456, 372, 'Filling up', 13, 700, GRASS, 'middle'), 2.3))
    defs = '<defs><marker id="arl" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M1 1 9 5 1 9" fill="none" stroke="%s" stroke-width="2.2"/></marker></defs>' % LIME
    return svg('navy', 'Offers, sibling discounts and an enrollment link filling the places in a session', defs + ''.join(b))


# ---------------------------------------------------------------- branches, your brand and reports
def academy(flow):
    b = []
    hub = (rect(170, 178, 170, 104, 20) + '<circle cx="204" cy="212" r="18" fill="%s"/>' % BLUE_T + ic('chart', 193, 201, 22) +
           T(230, 207, 'ALL BRANCHES', 10, 700, MUTED, ls=.6) + T(230, 228, 'One view', 15, 700) +
           ''.join(rect(190 + k * 26, 268 - hgt, 16, hgt, 4, c) for k, (hgt, c) in enumerate(((22, BLUE), (30, GRASS), (16, BLUE), (34, GRASS), (26, BLUE)))))
    pins = [(70, 90, 'Main branch'), (68, 380, 'Second branch'), (300, 72, 'New branch')]
    for k, (x, y, n) in enumerate(pins):
        b.append(line('M%d %d L%d %d' % (x + 18, y + 4, 255, 230), .3 + .1 * k, LIME, 2, .6))
    b.append(pop(hub, .05))
    for k, (x, y, n) in enumerate(pins):
        p = ('<path d="M%d %d c-14 -16 -20 -24 -20 -32 a20 20 0 0 1 40 0 c0 8 -6 16 -20 32z" fill="%s"/>' % (x + 18, y + 26, LIME) +
             ic('branch', x + 8, y - 16, 20, PITCH, 2) + T(x + 18, y + 48, n, 13, 600, '#fff', 'middle'))
        b.append(pop(p, .6 + .15 * k))
    # your brand: an app icon in your colours
    phone = rect(410, 60, 160, 300, 30, '#fff') + rect(424, 76, 132, 268, 20, '#F1F5F9')
    phone += '<path d="M490 140 l38 14 v30 c0 26 -18 42 -38 50 c-20 -8 -38 -24 -38 -50 v-30z" fill="#7C3AED"/>' + ic('star', 478, 168, 24, '#fff', 2)
    phone += T(490, 262, 'Your academy', 14, 700, INK, 'middle') + T(490, 282, 'Your colours', 12, 500, MUTED, 'middle')
    b.append(pop(phone, .9))
    sw = ''.join('<circle cx="%d" cy="392" r="13" fill="%s" stroke="#fff" stroke-width="3"/>' % (450 + k * 40, c) for k, c in enumerate(('#7C3AED', '#EA580C', '#0EA5E9', GRASS)))
    b.append(pop(sw + T(490, 432, 'White label', 13, 600, '#fff', 'middle'), 1.3))
    return svg('pitch', 'Branches joined in one view for the owner, and the app in your academy\u2019s own colours', ''.join(b))


ART = dict(fees=fees, schedules=schedules, attendance=attendance, progress=progress, tournaments=tournaments,
           courts=courts, promotions=promotions, academy=academy)
