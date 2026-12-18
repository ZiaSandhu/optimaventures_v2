"""Sound familiar?: today's desk for each part, and the same desk with Optima CRM (real screens).
Seen from above, 1200 x 675. Drawn here; the screens are real Optima CRM screenshots."""
import math

W, H = 1200, 675
SUF = ['x']
DEFS = '<defs><filter id="dsh-{k}" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="3" dy="7" stdDeviation="6" flood-color="#3B2A14" flood-opacity=".22"/></filter></defs>'  # %s: the part, so ids differ between pages


def wood():
    g = ''.join('<path d="M0,%d C300,%d 700,%d 1200,%d" stroke="#C9AF8B" stroke-width="%s" fill="none" opacity=".55"/>'
                % (y, y + 8, y - 10, y + 4, 1 + (y % 3)) for y in range(30, 675, 46))
    return '<rect width="%d" height="%d" fill="#D9C3A3"/>%s' % (W, H, g)


def grp(x, y, rot, inner, sh=True):
    return '<g transform="translate(%s,%s) rotate(%s)"%s>%s</g>' % (x, y, rot, ' filter="url(#dsh-%s)"' % SUF[0] if sh else '', inner)


def text(x, y, t, size=14, fill='#454A5A', weight=500, hand=False, anchor='start'):
    cls = ' class="hand"' if hand else ''
    return '<text%s x="%s" y="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s">%s</text>' % (cls, x, y, size, weight, fill, anchor, t)


def paper(w, h, title='', lines=8, col='#fff'):
    out = '<rect width="%d" height="%d" rx="3" fill="%s"/>' % (w, h, col)
    y0 = 30
    if title:
        out += text(20, 34, title, 16, '#1A1B27', 700)
        y0 = 58
    for i in range(lines):
        y = y0 + i * ((h - y0 - 20) / max(lines, 1))
        out += '<rect x="20" y="%d" width="%d" height="6" rx="3" fill="#E4DDD2"/>' % (y, (w - 40) * (0.95 - (i % 3) * 0.17))
    return out


def sheet(w, h, title, rows=10, marks=(), hi=()):
    out = '<rect width="%d" height="%d" rx="3" fill="#fff"/>' % (w, h)
    out += '<rect width="%d" height="30" rx="3" fill="#2E8B57"/>' % w + text(14, 20, title, 13, '#fff', 600)
    rh = (h - 44) / rows
    cols = [0, .34, .62, .84, 1]
    for r in range(rows):
        y = 38 + r * rh
        if r in hi:
            out += '<rect x="6" y="%d" width="%d" height="%d" fill="#FFF2A8"/>' % (y, w - 12, rh)
        out += '<path d="M6,%d H%d" stroke="#E4E9E6"/>' % (y + rh, w - 6)
        for c in range(4):
            x = 12 + cols[c] * (w - 24)
            out += '<rect x="%d" y="%d" width="%d" height="5" rx="2.5" fill="#CBD6D0"/>' % (x, y + rh / 2 - 2, (cols[c + 1] - cols[c]) * (w - 24) * .62)
    for c in cols[1:-1]:
        out += '<path d="M%d,30 V%d" stroke="#E4E9E6"/>' % (12 + c * (w - 24), h - 6)
    for r, c in marks:
        out += '<ellipse cx="%d" cy="%d" rx="44" ry="14" fill="none" stroke="#D0362B" stroke-width="3" transform="rotate(-6 %d %d)"/>' % (
            12 + c * (w - 24) + 40, 38 + r * rh + rh / 2, 12 + c * (w - 24) + 40, 38 + r * rh + rh / 2)
    return out


def sticky(t1, t2='', col='#F6E27A'):
    return ('<rect width="150" height="140" fill="%s"/><rect width="150" height="22" fill="#000" opacity=".05"/>' % col
            + text(14, 62, t1, 20, '#3A3320', 600, True) + (text(14, 92, t2, 20, '#3A3320', 600, True) if t2 else ''))


def phone(kind='badge', img=None, lines=()):
    out = '<rect width="104" height="206" rx="16" fill="#1A1B27"/><rect x="6" y="8" width="92" height="190" rx="11" fill="#F4F1FA"/>'
    if img:
        cid = 'pc-%s-%s' % (SUF[0], img.split('.')[0])
        out += ('<clipPath id="%s"><rect x="6" y="8" width="92" height="190" rx="11"/></clipPath>'
                '<image href="assets/%s" x="6" y="8" width="92" height="190" preserveAspectRatio="xMidYMin slice" clip-path="url(#%s)"/>' % (cid, img, cid))
    elif kind == 'chat':
        for i, t in enumerate(lines):
            y = 26 + i * 52
            mine = i % 2
            out += '<rect x="%d" y="%d" width="74" height="42" rx="10" fill="%s"/>' % (18 if mine else 12, y, '#D9F7D5' if mine else '#fff')
            out += text(22 if mine else 16, y + 17, t[0], 10, '#1A1B27', 600) + (text(22 if mine else 16, y + 31, t[1], 10, '#1A1B27', 600) if len(t) > 1 else '')
    elif kind == 'photo':
        out += ('<rect x="6" y="40" width="92" height="96" fill="#E6EEF5"/><rect x="18" y="62" width="68" height="26" rx="5" fill="#fff" stroke="#C9D3DC"/>'
                '<path d="M30,96 q4,8 0,11 q-4,-3 0,-11Z M52,100 q4,8 0,11 q-4,-3 0,-11Z M74,96 q4,8 0,11 q-4,-3 0,-11Z" fill="#6FA8DC"/>')
        for i, t in enumerate(lines):
            out += text(14, 156 + i * 16, t, 10.5, '#1A1B27', 600)
    elif kind == 'calm':
        out += '<rect x="6" y="8" width="92" height="22" fill="#5E35B1"/>'
        for i in range(4):
            out += '<rect x="14" y="%d" width="76" height="30" rx="8" fill="#fff"/><circle cx="28" cy="%d" r="7" fill="#E3F4E8"/>' % (40 + i * 38, 55 + i * 38)
            out += '<path d="M24.5,%d l2.5,3 l5,-6" fill="none" stroke="#2E9B57" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>' % (55 + i * 38)
            out += '<rect x="40" y="%d" width="%d" height="6" rx="3" fill="#DCD5E8"/>' % (51 + i * 38, 40 - (i % 2) * 12)
    else:
        for i in range(4):
            out += '<rect x="14" y="%d" width="76" height="30" rx="8" fill="#fff"/><circle cx="28" cy="%d" r="7" fill="#CFC6E6"/>' % (30 + i * 40, 45 + i * 40)
    if kind in ('badge', 'chat', 'photo') and not img:
        out += '<circle cx="96" cy="10" r="13" fill="#D0362B"/>'
    return out


def calm_screen(w, sh):
    """A drawn, calm screen: one tidy list with ticks. Not the real system (no screens on the site)."""
    out = '<rect width="%d" height="%d" fill="#FBFAFD"/><rect width="%d" height="%d" fill="#5E35B1"/>' % (w, sh, w, int(sh * .11))
    out += '<rect x="%d" y="%d" width="%d" height="%d" rx="6" fill="#fff" opacity=".35"/>' % (w * .04, sh * .035, w * .18, sh * .04)
    rows, top, rh = 5, sh * .2, sh * .14
    for i in range(rows):
        y = top + i * rh
        out += '<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="#fff" stroke="#ECE7F4"/>' % (w * .05, y, w * .9, rh * .78)
        out += '<circle cx="%d" cy="%d" r="%d" fill="#E3F4E8"/>' % (w * .1, y + rh * .39, rh * .22)
        out += '<path d="M%d,%d l%d,%d l%d,%d" fill="none" stroke="#2E9B57" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % (
            w * .1 - rh * .1, y + rh * .39, rh * .07, rh * .08, rh * .13, -rh * .16)
        out += '<rect x="%d" y="%d" width="%d" height="%d" rx="4" fill="#DCD5E8"/>' % (w * .16, y + rh * .22, w * (.34 + (i % 3) * .08), rh * .13)
        out += '<rect x="%d" y="%d" width="%d" height="%d" rx="4" fill="#EEEAF4"/>' % (w * .16, y + rh * .46, w * (.22 + (i % 2) * .1), rh * .11)
        out += '<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s"/>' % (w * .76, y + rh * .24, w * .13, rh * .3, rh * .15, ['#E3F4E8', '#EDE7F7', '#E3F4E8', '#FFF1D6', '#E3F4E8'][i])
    return out


def laptop(w, img, ih):
    """A flat lay laptop: the screen above the keyboard. Drawn, never a real screenshot."""
    sh = int(w * ih)
    out = '<rect x="-14" y="-14" width="%d" height="%d" rx="14" fill="#2B2F3A"/>' % (w + 28, sh + 28)
    out += calm_screen(w, sh)
    ky = sh + 14
    out += '<rect x="-30" y="%d" width="%d" height="%d" rx="14" fill="#C9CDD6"/>' % (ky, w + 60, int(w * .36))
    for r in range(4):
        out += '<rect x="%d" y="%d" width="%d" height="%d" rx="4" fill="#B3B8C3"/>' % (0, ky + 18 + r * 26, w, 18)
    out += '<rect x="%d" y="%d" width="%d" height="%d" rx="8" fill="#B3B8C3"/>' % (w * .34, ky + 18 + 4 * 26 + 6, w * .32, int(w * .36) - (18 + 4 * 26 + 18))
    return out


def coffee():
    return '<circle r="44" fill="#F3EEE6"/><circle r="32" fill="#6B4630"/><circle r="32" fill="none" stroke="#fff" stroke-width="5"/><rect x="38" y="-8" width="24" height="16" rx="8" fill="#F3EEE6"/>'


def plant():
    leaves = ''.join('<ellipse cx="0" cy="-42" rx="15" ry="40" fill="%s" transform="rotate(%d)"/>' % ('#6E8B5B' if i % 2 else '#7FA06A', i * 45) for i in range(8))
    return '<circle r="58" fill="#C2AD8E"/><circle r="48" fill="#7A6247"/>' + leaves + '<circle r="10" fill="#5D7A4B"/>'


def pen(c='#1A1B27'):
    return '<rect width="190" height="12" rx="6" fill="%s"/><rect x="160" width="30" height="12" rx="6" fill="#C9A227"/>' % c


def cheques(n=7):
    out = ''
    for i in range(n):
        out += ('<g transform="translate(%d,%d) rotate(%d)"><rect width="300" height="130" rx="6" fill="#DCEFE4" stroke="#8FBFA4" stroke-width="2"/>'
                '<rect x="20" y="26" width="140" height="8" rx="4" fill="#9CCDB2"/><rect x="20" y="58" width="220" height="6" rx="3" fill="#B5D9C4"/>'
                '<rect x="20" y="82" width="160" height="6" rx="3" fill="#B5D9C4"/><rect x="200" y="94" width="80" height="14" rx="3" fill="#fff"/></g>'
                % (i * 3, -i * 5, (i % 3 - 1) * 3))
    out += '<path d="M-6,60 H310" stroke="#B5523A" stroke-width="5"/><path d="M150,-40 V140" stroke="#B5523A" stroke-width="5"/>'
    return out


def folder(label, col='#E7C77D'):
    return ('<path d="M0,20 h90 l16,-20 h110 v20 h134 v220 h-350Z" fill="%s"/><rect y="26" width="350" height="214" rx="3" fill="%s"/>'
            '<rect x="22" y="56" width="180" height="40" rx="3" fill="#fff"/>' % (col, col) + text(34, 83, label, 18, '#1A1B27', 600, True))


def calendar():
    out = '<rect width="300" height="260" rx="4" fill="#fff"/><rect width="300" height="44" rx="4" fill="#C0392B"/>' + text(18, 29, 'Rent due', 18, '#fff', 700)
    for r in range(5):
        for c in range(7):
            out += '<rect x="%d" y="%d" width="32" height="30" rx="3" fill="#F5F1EA"/>' % (14 + c * 40, 56 + r * 38)
    for r, c in ((0, 2), (2, 5), (3, 1), (4, 4)):
        out += '<circle cx="%d" cy="%d" r="20" fill="none" stroke="#D0362B" stroke-width="3"/>' % (30 + c * 40, 71 + r * 38)
    return out


def keys():
    return ('<circle r="26" fill="none" stroke="#9AA0A8" stroke-width="5"/><g transform="rotate(30)"><rect x="18" y="-8" width="80" height="16" rx="6" fill="#C9A227"/>'
            '<rect x="80" y="8" width="8" height="12" fill="#C9A227"/></g><g transform="rotate(-40)"><rect x="18" y="-7" width="70" height="14" rx="6" fill="#9AA0A8"/></g>')


def calc():
    out = '<rect width="150" height="220" rx="14" fill="#2B2F3A"/><rect x="14" y="16" width="122" height="44" rx="6" fill="#B8C7B0"/>'
    for r in range(4):
        for c in range(3):
            out += '<rect x="%d" y="%d" width="34" height="30" rx="6" fill="#4A4F5C"/>' % (16 + c * 42, 76 + r * 36)
    return out


def listing_print(portal, price, new_price):
    return ('<rect width="250" height="330" rx="3" fill="#fff"/><rect x="18" y="18" width="214" height="120" fill="#C9D6E2"/>'
            '<path d="M18,138 L80,80 L130,120 L170,92 L232,138Z" fill="#A9BACB"/>'
            + text(18, 166, portal, 15, '#5E35B1', 700) + text(18, 196, '2 bed, Marina', 17, '#1A1B27', 700)
            + text(18, 228, price, 18, '#1A1B27', 700) + '<path d="M16,222 L%d,222" stroke="#D0362B" stroke-width="3"/>' % (24 + len(price) * 10)
            + text(30, 262, new_price, 22, '#D0362B', 600, True)
            + ''.join('<rect x="18" y="%d" width="%d" height="6" rx="3" fill="#E4DDD2"/>' % (284 + i * 14, 190 - i * 50) for i in range(2)))


def units_sheet():
    out = '<rect width="560" height="420" rx="3" fill="#fff"/>' + text(20, 36, 'Tower A availability (printed Monday)', 17, '#1A1B27', 700)
    for r in range(6):
        for c in range(8):
            x, y = 20 + c * 66, 56 + r * 56
            out += '<rect x="%d" y="%d" width="58" height="46" rx="4" fill="#F4F1EA" stroke="#DED6C8"/>' % (x, y)
            out += text(x + 29, y + 28, '%d0%d' % (12 - r, c + 1), 11, '#8A8F9E', 600, anchor='middle')
    for r, c in ((0, 2), (1, 4), (2, 1), (3, 6), (4, 3), (5, 5), (1, 0)):
        x, y = 20 + c * 66, 56 + r * 56
        out += '<path d="M%d,%d L%d,%d M%d,%d L%d,%d" stroke="#D0362B" stroke-width="3.5"/>' % (x + 6, y + 6, x + 52, y + 40, x + 52, y + 6, x + 6, y + 40)
    out += '<circle cx="317" cy="135" r="34" fill="none" stroke="#2D6CDF" stroke-width="3.5"/>' + text(358, 120, 'sold?', 22, '#2D6CDF', 600, True)
    out += text(150, 405, 'hold for Ahmed till Thu', 20, '#2D6CDF', 600, True)
    return out


def doc_print(title, lines=9):
    return paper(300, 380, title, lines) + '<rect x="20" y="320" width="120" height="30" fill="none" stroke="#D0362B" stroke-width="2.5"/>' + text(30, 341, 'DRAFT', 16, '#D0362B', 700)


def notebook():
    return '<rect width="230" height="300" rx="10" fill="#3A3F55"/><rect x="190" width="10" height="300" fill="#E0A43B"/>'


def roll():
    return '<rect width="320" height="60" rx="30" fill="#EDE6DA"/><ellipse cx="300" cy="30" rx="14" ry="30" fill="#D8CDBB"/><path d="M40,0 V60 M120,0 V60" stroke="#D8CDBB" stroke-width="3"/>'


# ---------- the four desks ----------
def lead():
    before = (grp(70, 70, -4, sheet(430, 310, 'Leads Nov.xlsx', 10, marks=[(3, .34)], hi=(1, 6)))
              + grp(540, 46, 5, paper(300, 380, 'Portal leads (printed)', 10))
              + grp(270, 350, 8, sheet(360, 250, 'Event list.xlsx', 8, hi=(2,)))
              + grp(880, 70, 6, sticky('Call back?', 'Which number?'))
              + grp(880, 270, -8, sticky('Who has', 'Sara’s lead??', '#F6B8C4'))
              + grp(690, 470, -4, sticky('Facebook leads', 'not in Excel!'))
              + grp(1060, 90, 8, phone('badge')) + grp(1050, 380, -10, phone('badge')) + grp(110, 470, -14, phone('badge'))
              + grp(1010, 600, 0, coffee()) + grp(560, 610, -20, pen()))
    after = (grp(300, 90, 0, laptop(600, None, .47))
             + grp(990, 170, 4, phone('calm')) + grp(120, 140, 0, plant(), False)
             + grp(60, 420, -6, notebook()) + grp(1040, 560, 0, coffee()) + grp(130, 640, -6, pen('#5E35B1')))
    return before, after


def brokerage():
    before = (grp(50, 40, -6, listing_print('Bayut', 'AED 1,850,000', '1.9M?')) + grp(330, 70, 4, listing_print('Property Finder', 'AED 1,900,000', '1.85M?'))
              + grp(610, 40, -3, listing_print('Dubizzle', 'AED 1,800,000', 'which one?'))
              + grp(130, 400, -5, sheet(420, 240, 'Commission split.xlsx', 7, marks=[(2, .62)], hi=(4,)))
              + grp(640, 420, 10, calc())
              + grp(960, 60, 7, phone('chat', lines=[('Is the deal', 'approved?'), ('Which price', 'is right?'), ('Who pays the', 'commission?')]))
              + grp(900, 400, -6, sticky('Finance needs', 'the invoice!', '#F6B8C4'))
              + grp(1080, 600, 0, coffee()))
    after = (grp(300, 90, 0, laptop(600, None, .47))
             + grp(990, 150, 4, phone('calm')) + grp(120, 140, 0, plant(), False)
             + grp(60, 420, -6, notebook()) + grp(1040, 560, 0, coffee()))
    return before, after


def pm():
    before = (grp(70, 120, -6, cheques()) + grp(440, 40, 4, folder('Tenancy 2026')) + grp(470, 250, -5, folder('Owners', '#D9B76A'))
              + grp(840, 50, 6, calendar())
              + grp(960, 360, -8, phone('photo', lines=['AC not cooling', 'again, please help']))
              + grp(110, 420, 5, sticky('Owner called', 'about the rent', '#F6B8C4'))
              + grp(640, 470, -6, sticky('Which cheque', 'bounced?'))
              + grp(380, 560, 0, keys()) + grp(1120, 610, 0, coffee()))
    after = (grp(300, 90, 0, laptop(600, None, .47))
             + grp(990, 150, 4, phone('calm')) + grp(120, 140, 0, plant(), False)
             + grp(150, 520, 0, keys()) + grp(1040, 560, 0, coffee()))
    return before, after


def developer():
    before = (grp(50, 50, -3, units_sheet()) + grp(640, 50, 5, doc_print('SPA draft v7.docx')) + grp(700, 380, -7, sheet(330, 230, 'Payment plan.xlsx', 7, hi=(3,)))
              + grp(1030, 70, 8, phone('chat', lines=[('Is 1204 still', 'available?'), ('My client', 'wants 1204'), ('Who reserved', '1204?')]))
              + grp(110, 520, -4, roll())
              + grp(510, 470, 6, sticky('Two brokers,', 'same unit!', '#F6B8C4'))
              + grp(1100, 600, 0, coffee()))
    after = (grp(300, 90, 0, laptop(600, None, .47))
             + grp(120, 140, 0, plant(), False) + grp(980, 180, 5, notebook()) + grp(1040, 580, 0, coffee()) + grp(60, 470, -4, roll()))
    return before, after


DESKS = {'lead-management': lead, 'brokerage-platform': brokerage, 'property-management': pm, 'developer-platform': developer}

LIST = {
    'lead-management': [('Leads sit in Facebook, the portal inboxes and Excel.', 'Every lead lands in one list, with its source.'),
                         ('Nobody knows who called whom.', 'Each lead has an agent, and the next step is saved on it.'),
                         ('Follow ups depend on memory.', 'The next follow up is on the lead and on the agent’s phone.')],
    'brokerage-platform': [('Each portal is updated by hand.', 'One listing, published to the portals.'),
                           ('Deals are agreed in chats.', 'Every deal goes through approval before it goes out.'),
                           ('Commission splits live in Excel.', 'Commission invoices and each agent’s share, in one place.')],
    'property-management': [('A drawer of post-dated cheques.', 'Every cheque on its contract, with its status.'),
                            ('Owners call to ask about the rent.', 'Owners see rent and repairs in the owner app.'),
                            ('Repair requests arrive on WhatsApp.', 'Tenants report problems in the tenant app, and each one is tracked.')],
    'developer-platform': [('Availability on a printed sheet.', 'A live board of units, the same for everyone.'),
                           ('Two brokers promise the same unit.', 'A reserved unit shows as reserved for everyone.'),
                           ('SPAs in Word and payment plans in Excel.', 'The SPA and every instalment follow from the reservation.')],
}
TITLE = {
    'lead-management': 'Leads everywhere, and <em>nobody sure</em> who called whom?',
    'brokerage-platform': 'Three portals, one deal chat and <em>a commission sheet?</em>',
    'property-management': 'A drawer of cheques and <em>owners on the phone?</em>',
    'developer-platform': 'A printed availability sheet and <em>two brokers on one unit?</em>',
}


def section(k):
    SUF[0] = {'lead-management': 'lm', 'brokerage-platform': 'bp', 'property-management': 'pm', 'developer-platform': 'dp'}[k]
    before, after = DESKS[k]()
    svg = lambda inner, label, defs: '<svg viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice" role="img" aria-label="%s">%s%s%s</svg>' % (W, H, label, defs, wood(), inner)
    li = ''.join('<li><s>%s</s><b>%s</b></li>' % (a, b) for a, b in LIST[k])
    return '''<section class="sec sf">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Sound familiar?</p><h2 class="h2">%s</h2></div><p class="lead">Drag the handle to see the same desk with Optima CRM: one place instead of ten.</p></div>
    <div class="ba" data-ba>
      <div class="ba-a">%s</div>
      <div class="ba-b">%s</div>
      <div class="ba-h"></div>
      <input type="range" min="0" max="100" value="50" aria-label="Compare today’s desk with Optima CRM">
      <span class="ba-l l">Today</span><span class="ba-l r">With Optima CRM</span>
    </div>
    <ul class="sf-l">%s</ul>
  </div>
</section>
''' % (TITLE[k], svg(after, 'The same desk with Optima CRM open on a laptop and a phone', DEFS.replace('{k}', SUF[0])), svg(before, 'A messy desk: printouts, sticky notes and phones', ''), li)
