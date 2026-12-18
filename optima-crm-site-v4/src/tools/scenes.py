"""The hand to hand stories of V4: people in rooms, joined by Optima CRM, five steps each.

Each scene is an SVG plus a list of steps. A step has a title, a line of text, a length, the room to show on a phone,
what happens (a: [ms, op, args...]) and how it ends (e: [op, args...]). pages.js plays them.
Everything the script touches carries data-k (never an id), so a page can hold the scene twice in the preview.
All names, units and dates in the scenes are examples, and the page says so.
"""
import json
import people as P

W, H, FL = 1200, 520, 470


# ---------- drawing helpers ----------
def rooms(spec, sfx='x'):
    """Rooms seen from the side: a soft light from above, a skirting board, a wooden floor and a pendant lamp in each room."""
    out = ['<defs><linearGradient id="wl-%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/>'
           '<stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".05"/></linearGradient>'
           '<radialGradient id="lg-%s"><stop offset="0" stop-color="#FFE9B8" stop-opacity=".55"/><stop offset="1" stop-color="#FFE9B8" stop-opacity="0"/></radialGradient>'
           '<linearGradient id="fl-%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9AE8A"/><stop offset="1" stop-color="#B39573"/></linearGradient></defs>' % (sfx, sfx, sfx),
           '<rect width="%d" height="%d" fill="#E7DCCB"/>' % (W, H)]
    for x0, x1, label, wall in spec:
        out.append('<rect x="%d" y="24" width="%d" height="446" fill="%s"/>' % (x0, x1 - x0, wall))
        out.append('<rect x="%d" y="24" width="%d" height="446" fill="url(#wl-%s)"/>' % (x0, x1 - x0, sfx))
        cx = (x0 + x1) // 2
        out.append('<ellipse cx="%d" cy="96" rx="%d" ry="90" fill="url(#lg-%s)"/>' % (cx, min(150, (x1 - x0) // 2), sfx))
        out.append('<path d="M%d,24 V54" stroke="#6B6255" stroke-width="1.5"/><path d="M%d,54 h28 l-8,-14 h-12Z" fill="#2B2F3A"/>'
                   '<ellipse cx="%d" cy="56" rx="9" ry="3" fill="#FFE9B8"/>' % (cx, cx - 14, cx))
        out.append('<rect x="%d" y="458" width="%d" height="12" fill="#fff" opacity=".7"/>' % (x0, x1 - x0))
        out.append('<text class="rl" x="%d" y="54">%s</text>' % (x0 + 20, label))
    for x0, _, _, _ in spec[1:]:
        out.append('<rect x="%d" y="24" width="12" height="476" fill="#D8CBB5"/><rect x="%d" y="24" width="3" height="476" fill="#fff" opacity=".35"/>' % (x0 - 12, x0 - 12))
    out.append('<rect x="0" y="0" width="%d" height="24" fill="#CDBFA9"/>' % W)
    out.append('<rect x="0" y="%d" width="%d" height="50" fill="url(#fl-%s)"/>' % (FL, W, sfx))
    out.append(''.join('<path d="M0,%d H%d" stroke="#A88B69" stroke-width="1" opacity=".6"/>' % (y, W) for y in (482, 494, 506)))
    out.append(''.join('<path d="M%d,%d v12" stroke="#A88B69" stroke-width="1" opacity=".6"/>' % (x, y)
                       for i, y in enumerate((470, 482, 494, 506)) for x in range(60 + i * 70, W, 240)))
    out.append('<rect x="0" y="%d" width="%d" height="3" fill="#8F7556" opacity=".5"/>' % (FL, W))
    return ''.join(out)


def art(x, y, w, h, img):
    """A framed photograph on the wall."""
    return ('<rect x="%d" y="%d" width="%d" height="%d" rx="2" fill="#2B2F3A"/><rect x="%d" y="%d" width="%d" height="%d" fill="#fff"/>'
            '<image href="assets/photos/%s" x="%d" y="%d" width="%d" height="%d" preserveAspectRatio="xMidYMid slice"/>'
            % (x - 4, y - 4, w + 8, h + 8, x, y, w, h, img, x + 8, y + 8, w - 16, h - 16))


def plant(x, s=1.0):
    return ('<g transform="translate(%s,%d) scale(%s)"><rect x="-15" y="-42" width="30" height="42" rx="4" fill="#C2AD8E"/>'
            '<g fill="#6E8B5B"><ellipse cx="-7" cy="-66" rx="8" ry="25" transform="rotate(-18 -7 -66)"/>'
            '<ellipse cx="9" cy="-70" rx="8" ry="27" transform="rotate(16 9 -70)"/><ellipse cx="1" cy="-76" rx="7" ry="28"/></g></g>' % (x, FL, s))


def window(x, y, w=168, h=238):
    return ('<rect x="%d" y="%d" width="%d" height="%d" fill="#fff"/>'
            '<image href="assets/photos/window.webp" x="%d" y="%d" width="%d" height="%d" preserveAspectRatio="xMidYMid slice"/>'
            '<path d="M%d,%d V%d M%d,%d H%d" stroke="#fff" stroke-width="5"/>'
            '<rect x="%d" y="%d" width="%d" height="10" rx="2" fill="#fff"/>'
            % (x, y, w, h, x + 4, y + 4, w - 8, h - 8, x + w // 2, y + 4, y + h - 4, x + 4, y + h // 2, x + w - 4, x - 6, y + h - 4, w + 12))


def sideboard(x0, x1):
    return ('<rect x="%d" y="420" width="%d" height="50" rx="4" fill="#E2D5C1"/><rect x="%d" y="420" width="%d" height="5" rx="2" fill="#D3C3AA"/>'
            % (x0, x1 - x0, x0, x1 - x0))


def desk(x0, x1, y=392):
    return ('<rect x="%d" y="%d" width="%d" height="10" rx="3" fill="#C2AD8E"/><rect x="%d" y="%d" width="8" height="%d" fill="#B39C7B"/>'
            '<rect x="%d" y="%d" width="8" height="%d" fill="#B39C7B"/>' % (x0, y, x1 - x0, x0 + 10, y + 10, FL - y - 10, x1 - 18, y + 10, FL - y - 10))


def screen(x, y, w, h, title, right):
    return ('<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="#1A1B27"/>'
            '<rect x="%d" y="%d" width="%d" height="%d" rx="7" fill="#fff"/>'
            '<rect x="%d" y="%d" width="%d" height="28" rx="7" fill="#5E35B1"/><rect x="%d" y="%d" width="%d" height="14" fill="#5E35B1"/>'
            '<text class="st-t" x="%d" y="%d">%s</text><text class="st-r" x="%d" y="%d" text-anchor="end">%s</text>'
            % (x, y, w, h, x + 7, y + 7, w - 14, h - 14, x + 7, y + 7, w - 14, x + 7, y + 21, w - 14, x + 21, y + 26, title, x + w - 19, y + 26, right))


def label(x, y, t):
    return '<text class="sl" x="%d" y="%d">%s</text>' % (x, y, t)


def chip(k, x, y, w, t='Waiting', s='wait'):
    return ('<g class="chip" data-k="%s" data-s="%s"><rect x="%d" y="%d" width="%d" height="22" rx="11"/>'
            '<text x="%s" y="%d" text-anchor="middle">%s</text></g>' % (k, s, x, y, w, x + w / 2, y + 15, t))


def tile(k, x, y, w, top, st='Pending', h=44, hidden=True):
    return ('<g class="tile%s" data-k="%s" data-s="wait"><rect x="%d" y="%d" width="%d" height="%d" rx="7"/>'
            '<text class="m" x="%s" y="%d" text-anchor="middle">%s</text><text class="st" x="%s" y="%d" text-anchor="middle">%s</text></g>'
            % ('' if hidden else ' show', k, x, y, w, h, x + w / 2, y + 18, top, x + w / 2, y + 35, st))


def arc(k, d):
    return '<path class="arc" data-k="%s" d="%s"/>' % (k, d)


DOC = ('<rect x="-14" y="-18" width="28" height="36" rx="3" fill="#fff" stroke="#CDBDA4"/>'
       '<path d="M-8,-9 H8 M-8,-3 H8 M-8,3 H4" stroke="#C9BFAF" stroke-width="2"/><circle cx="6" cy="10" r="5" fill="#E0A43B"/>')
CHEQUES = ('<rect x="-22" y="-2" width="34" height="16" rx="2" fill="#DCEFE4" stroke="#8FBFA4" transform="rotate(-10)"/>'
           '<rect x="-18" y="4" width="34" height="16" rx="2" fill="#DCEFE4" stroke="#8FBFA4" transform="rotate(6)"/>')
XLS = ('<rect x="-16" y="-19" width="32" height="38" rx="3" fill="#fff" stroke="#8FBFA4"/><rect x="-16" y="-19" width="32" height="9" rx="3" fill="#2E8B57"/>'
       '<path d="M-10,-4 H10 M-10,2 H10 M-10,8 H10 M-3,-8 V13" stroke="#B5D9C4" stroke-width="1.6"/>')
COIN = ('<circle r="13" fill="#E0A43B"/><circle r="9" fill="none" stroke="#F6D9A1" stroke-width="2"/>'
        '<text y="4.5" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">AED</text>')


def flyer(k, inner):
    return '<g class="fl" data-k="%s">%s</g>' % (k, inner)


def card(k, t, w=None):
    w = w or int(len(t) * 6.9 + 40)
    return flyer(k, '<rect x="%s" y="-15" width="%d" height="30" rx="9" fill="#fff" stroke="#5E35B1" stroke-width="1.5"/>'
                    '<circle cx="%s" cy="0" r="4" fill="#5E35B1"/><text class="fc" x="%s" y="4">%s</text>' % (-w / 2, w, -w / 2 + 14, -w / 2 + 24, t))


def svg(body, people, fly, arcs, aria, extra_end=''):
    return ('<svg class="scn" viewBox="0 0 %d %d" role="img" aria-label="%s">%s%s<g class="arcs">%s</g><g class="fly">%s</g>%s</svg>'
            % (W, H, aria, body, people, arcs, fly, extra_end))


def walker(name, x, k, label):
    return '<g class="wk" data-k="%s-g" style="transform:translate(%dpx,%dpx)">%s</g>' % (k, x, FL, P.cast(name, 0, 0, k, label=label))


# ---------- Property Management ----------
def pm():
    body = rooms([(0, 306, 'The owner', '#EADFCF'), (318, 770, 'Your office', '#F8F3EB'), (782, 1200, 'Apartment 1204', '#F1E8DB')], 'pm')
    body += art(40, 112, 120, 96, 'villas-aerial.webp') + plant(253)
    body += sideboard(352, 642) + plant(604, .8)
    body += window(800, 92) + ('<rect x="1140" y="196" width="60" height="274" fill="#4A4036"/><rect x="1134" y="190" width="8" height="280" fill="#D8CBB5"/>'
                               '<g><rect x="995" y="182" width="130" height="44" rx="8" fill="#fff" stroke="#DED6C8"/>'
                               '<path d="M1005,214 H1115" stroke="#E6DFD3" stroke-width="3" stroke-linecap="round"/><circle cx="1110" cy="194" r="3" fill="#7BC6A2"/></g>'
                               '<g class="drips" fill="#6FA8DC"><path d="M1030,234 q4,8 0,11 q-4,-3 0,-11Z"/><path d="M1062,236 q4,8 0,11 q-4,-3 0,-11Z"/><path d="M1094,234 q4,8 0,11 q-4,-3 0,-11Z"/></g>'
                               '<g class="cool" fill="none" stroke="#8EC5EA" stroke-width="3" stroke-linecap="round"><path d="M1015,240 q10,8 0,16 q-10,8 0,16"/>'
                               '<path d="M1060,240 q10,8 0,16 q-10,8 0,16"/><path d="M1105,240 q10,8 0,16 q-10,8 0,16"/></g>')
    body += screen(334, 72, 330, 234, 'Optima CRM', 'Apartment 1204')
    body += label(355, 133, 'Owner agreement') + label(355, 165, 'Tenancy contract') + label(355, 195, 'Rent cheques') + label(355, 279, 'Maintenance')
    body += chip('cA', 550, 117, 95) + chip('cB', 550, 149, 95) + chip('cD', 515, 263, 130)
    body += ''.join(tile('t%d' % n, 355 + n * 74, 202, 68, m) for n, m in enumerate(['Jan', 'Apr', 'Jul', 'Oct']))
    people = P.cast('owner', 150, k='owner', label='Owner') + P.cast('pm', 716, k='pm', label='Property manager') + P.cast('tenant', 880, k='tenant', label='Tenant')
    people += walker('tech', 1270, 'tech', 'Technician')
    fly = flyer('fDoc', DOC) + flyer('fDocs', CHEQUES + '<g transform="translate(10,-8)">%s</g>' % DOC) + card('fReq', 'AC not cooling') + card('fJob', 'Job for you') + card('fOwn', 'Statement updated')
    arcs = (arc('a1', 'M245,312 Q420,150 597,128') + arc('a2', 'M785,312 Q650,330 520,236') + arc('a4', 'M892,335 Q760,360 585,274')
            + arc('a4b', 'M585,274 Q900,150 1150,300') + arc('a5', 'M450,128 Q250,160 138,336'))
    steps = [
        dict(t='The owner hands over the unit', d='The owner’s management agreement is saved on the unit and approved.', dur=4400, room=150,
             a=[[200, 'cls', 'owner', 'giveR', 1], [700, 'arc', 'a1', 1], [700, 'fly', 'fDoc', 245, 312, 597, 128], [2200, 'chip', 'cA', 'info', 'Received'],
                [2700, 'tap', 'pm'], [3000, 'chip', 'cA', 'ok', 'Approved'], [3200, 'cls', 'owner', 'giveR', 0], [3200, 'arc', 'a1', 0]],
             e=[['chip', 'cA', 'ok', 'Approved']]),
        dict(t='The tenant moves in', d='The tenancy contract is signed and the rent cheques are entered, each with its date.', dur=4800, room=640,
             a=[[200, 'cls', 'tenant', 'giveL', 1], [700, 'arc', 'a2', 1], [700, 'fly', 'fDocs', 785, 312, 520, 236], [2200, 'chip', 'cB', 'ok', 'Signed'],
                [2500, 'show', 't0', 1], [2750, 'show', 't1', 1], [3000, 'show', 't2', 1], [3250, 'show', 't3', 1], [3300, 'cls', 'tenant', 'giveL', 0], [3300, 'arc', 'a2', 0]],
             e=[['chip', 'cB', 'ok', 'Signed'], ['show', 't0', 1], ['show', 't1', 1], ['show', 't2', 1], ['show', 't3', 1]]),
        dict(t='Every cheque is tracked', d='Each cheque shows when it is deposited and cleared. A bounced cheque turns red on the unit.', dur=5800, room=500,
             a=[[300, 'tile', 't0', 'info', 'Deposited'], [1100, 'tile', 't0', 'ok', 'Cleared'], [1800, 'tile', 't1', 'info', 'Deposited'], [2600, 'tile', 't1', 'ok', 'Cleared'],
                [3300, 'tile', 't2', 'info', 'Deposited'], [4200, 'tile', 't2', 'bad', 'Bounced'], [4200, 'cls', 't2', 'alarm', 1], [4200, 'cls', 'pm', 'alert', 1], [4300, 'tap', 'pm']],
             e=[['tile', 't0', 'ok', 'Cleared'], ['tile', 't1', 'ok', 'Cleared'], ['tile', 't2', 'bad', 'Bounced'], ['cls', 'pm', 'alert', 1]]),
        dict(t='The AC stops cooling', d='The tenant reports it in the tenant app. Your team sends a technician and closes the job when it is done.', dur=10200, room=950,
             a=[[0, 'scene', 'leak', 1], [900, 'cls', 'tenant', 'lit', 1], [1400, 'arc', 'a4', 1], [1400, 'fly', 'fReq', 892, 335, 585, 274],
                [2900, 'chip', 'cD', 'bad', 'AC not cooling'], [2900, 'arc', 'a4', 0], [3300, 'tap', 'pm'], [3700, 'chip', 'cD', 'info', 'Technician sent'],
                [3700, 'arc', 'a4b', 1], [3700, 'fly', 'fJob', 585, 274, 1150, 300, 1600], [4300, 'walk', 'tech', 1270, 1060, 2600], [5400, 'arc', 'a4b', 0],
                [7100, 'cls', 'tech', 'up', 1], [8300, 'scene', 'leak', 0], [8300, 'scene', 'cool', 1], [8800, 'chip', 'cD', 'ok', 'Done'],
                [9200, 'cls', 'tech', 'up', 0], [9200, 'cls', 'tenant', 'lit', 0]],
             e=[['chip', 'cD', 'ok', 'Done'], ['place', 'tech', 1060], ['scene', 'cool', 1]]),
        dict(t='The owner sees it all', d='Rent and repairs show in the owner app, without a phone call.', dur=4600, room=300,
             a=[[300, 'arc', 'a5', 1], [300, 'fly', 'fOwn', 450, 128, 138, 336], [1800, 'cls', 'owner', 'lit', 1], [1800, 'cls', 'owner', 'nod', 1], [1800, 'arc', 'a5', 0]],
             e=[['cls', 'owner', 'lit', 1]]),
    ]
    reset = [['place', 'tech', 1270]]
    return dict(svg=svg(body, people, fly, arcs, 'Illustration: an owner, a property manager, a tenant and a technician, linked by Optima CRM'),
                steps=steps, reset=reset, note='Example: the unit, names and dates are made up.')


# ---------- Lead Management ----------
def lead():
    body = rooms([(0, 330, 'Where leads come from', '#EEE6DA'), (342, 800, 'Optima CRM', '#F8F3EB'), (812, 1200, 'Your sales team', '#F1E8DB')], 'lm')
    src = ['Facebook lead form', 'Property portals', 'Website form', 'Excel sheet']
    for i, t in enumerate(src):
        y = 82 + i * 40
        body += ('<g class="src" data-k="s%d"><rect x="22" y="%d" width="196" height="30" rx="15"/><circle cx="40" cy="%d" r="5"/>'
                 '<text x="54" y="%d">%s</text></g>' % (i, y, y + 15, y + 20, t))
    body += plant(300, .75)
    body += screen(360, 72, 420, 262, 'Optima CRM · Leads', 'All sources')
    body += ('<text class="sh" x="380" y="124">Lead</text><text class="sh" x="512" y="124">Source</text><text class="sh" x="632" y="124">Status</text>'
             '<path d="M378,131 H762" stroke="#EEE8DE"/>')
    rows = [('Sara K.', 'Facebook'), ('Ahmed R.', 'Portal'), ('Priya S.', 'Website'), ('Omar H.', 'Excel'), ('Lina M.', 'Excel')]
    for i, (n, s) in enumerate(rows):
        y = 140 + i * 36
        body += ('<g class="row" data-k="r%d"><rect x="372" y="%d" width="396" height="30" rx="6" fill="#FBF9F5"/>'
                 '<text class="sn" x="384" y="%d">%s</text>' % (i, y, y + 20, n)
                 + chip('src%d' % i, 506, y + 4, 104, s, 'info') + chip('st%d' % i, 624, y + 4, 136, 'New', 'wait') + '</g>')
    body += window(1040, 92, 140, 200) + sideboard(832, 1020) + art(850, 110, 150, 100, 'marina-golden.webp')
    people = P.cast('buyer', 100, k='buyer', label='Buyer') + P.cast('marketing', 240, k='mkt', label='Marketing')
    people += P.cast('agent', 900, k='agent', label='Agent') + P.cast('manager', 1090, k='mgr', label='Sales manager')
    fly = card('fLead', 'New Facebook lead') + flyer('fXls', XLS) + card('fWeb', 'Website form') + card('fPor', 'Portal lead') + card('fAsg', 'New lead for you') + card('fMgr', 'Every lead, every agent')
    arcs = (arc('a1', 'M112,336 Q300,100 560,155') + arc('a2', 'M240,330 Q400,420 560,300') + arc('a3', 'M700,155 Q850,120 912,336')
            + arc('a5', 'M700,300 Q930,420 1090,336'))
    steps = [
        dict(t='A buyer fills in your Facebook form', d='The lead arrives in Optima CRM with its source, while the buyer is still on her phone.', dur=4200, room=200,
             a=[[200, 'cls', 'buyer', 'lit', 1], [400, 'cls', 's0', 'on', 1], [800, 'arc', 'a1', 1], [800, 'fly', 'fLead', 112, 336, 560, 155],
                [2200, 'show', 'r0', 1], [2600, 'arc', 'a1', 0], [3400, 'cls', 'buyer', 'lit', 0]],
             e=[['show', 'r0', 1], ['cls', 's0', 'on', 1]]),
        dict(t='Every source lands in one list', d='Portal leads, website forms and the rows of an old Excel sheet join the same list.', dur=5200, room=420,
             a=[[200, 'cls', 's1', 'on', 1], [200, 'fly', 'fPor', 120, 140, 560, 191, 1300], [1300, 'show', 'r1', 1],
                [1100, 'cls', 's2', 'on', 1], [1100, 'fly', 'fWeb', 120, 180, 560, 227, 1300], [2200, 'show', 'r2', 1],
                [2300, 'cls', 's3', 'on', 1], [2300, 'tap', 'mkt'], [2500, 'arc', 'a2', 1], [2500, 'fly', 'fXls', 240, 330, 560, 300],
                [3800, 'show', 'r3', 1], [4050, 'show', 'r4', 1], [4200, 'arc', 'a2', 0]],
             e=[['show', 'r1', 1], ['show', 'r2', 1], ['show', 'r3', 1], ['show', 'r4', 1], ['cls', 's1', 'on', 1], ['cls', 's2', 'on', 1], ['cls', 's3', 'on', 1]]),
        dict(t='Each lead goes to an agent', d='Leads are assigned as they arrive, and the agent gets the new lead on his phone.', dur=4600, room=760,
             a=[[300, 'chip', 'st0', 'ok', 'Assigned'], [600, 'chip', 'st1', 'ok', 'Assigned'], [900, 'chip', 'st2', 'ok', 'Assigned'],
                [1200, 'chip', 'st3', 'ok', 'Assigned'], [1500, 'chip', 'st4', 'ok', 'Assigned'], [1700, 'arc', 'a3', 1], [1700, 'fly', 'fAsg', 700, 155, 912, 336],
                [3100, 'cls', 'agent', 'lit', 1], [3300, 'arc', 'a3', 0]],
             e=[['chip', 'st0', 'ok', 'Assigned'], ['chip', 'st1', 'ok', 'Assigned'], ['chip', 'st2', 'ok', 'Assigned'], ['chip', 'st3', 'ok', 'Assigned'],
                ['chip', 'st4', 'ok', 'Assigned'], ['cls', 'agent', 'lit', 1]]),
        dict(t='The agent calls and sets a follow up', d='The call and the next follow up are saved on the lead, so nobody has to remember them.', dur=4600, room=900,
             a=[[300, 'cls', 'agent', 'call', 1], [2200, 'chip', 'st0', 'info', 'Called'], [3000, 'chip', 'st0', 'ok', 'Follow up Thu'], [3600, 'cls', 'agent', 'call', 0]],
             e=[['chip', 'st0', 'ok', 'Follow up Thu'], ['cls', 'agent', 'lit', 1]]),
        dict(t='The manager sees every lead', d='Every lead, its source, its agent and its status, without asking anyone.', dur=4400, room=1000,
             a=[[300, 'arc', 'a5', 1], [300, 'fly', 'fMgr', 700, 300, 1090, 336, 1600], [1800, 'cls', 'mgr', 'lit', 1], [1900, 'tap', 'mgr'],
                [2200, 'cls', 'mgr', 'nod', 1], [2200, 'arc', 'a5', 0]],
             e=[['cls', 'mgr', 'lit', 1]]),
    ]
    return dict(svg=svg(body, people, fly, arcs, 'Illustration: a buyer and a marketing person on one side, an agent and a sales manager on the other, linked by Optima CRM'),
                steps=steps, reset=[], note='Example: the names in this picture are made up.')


# ---------- Brokerage ----------
def brokerage():
    body = rooms([(0, 330, 'Your office', '#EEE6DA'), (342, 800, 'Optima CRM', '#F8F3EB'), (812, 1200, 'The buyer', '#F1E8DB')], 'bp')
    body += art(30, 104, 140, 96, 'living-room.webp')
    body += screen(356, 72, 330, 266, 'Optima CRM', '2 bed, Marina')
    body += label(376, 128, 'Listing') + chip('cL', 566, 112, 104)
    body += label(376, 160, 'Portals')
    body += ''.join(tile('p%d' % n, 372 + n * 102, 168, 96, t, 'Waiting', 40, hidden=False) for n, t in enumerate(['Bayut', 'Property Finder', 'Dubizzle']))
    body += label(376, 238, 'Deal') + chip('cDl', 540, 222, 130)
    body += label(376, 272, 'Commission') + chip('cC', 540, 256, 130)
    body += label(376, 306, 'Agent\u2019s share') + chip('cS', 540, 290, 130)
    body += window(930, 92, 168, 238) + plant(1150, .8) + sideboard(366, 560)
    people = P.cast('agent', 100, k='agent', label='Agent') + P.cast('manager', 240, k='mgr', label='Team leader')
    people += P.cast('finance', 740, k='fin', label='Finance') + P.cast('buyer', 900, k='buyer', label='Buyer')
    fly = card('fList', 'One listing') + card('fView', 'Viewing booked') + card('fOffer', 'Offer') + card('fDeal', 'Deal for approval') + flyer('fCoin', COIN)
    arcs = (arc('a1', 'M112,336 Q300,90 560,125') + arc('a2', 'M912,336 Q800,250 640,234') + arc('a3', 'M112,336 Q350,420 560,236')
            + arc('a4', 'M240,330 Q400,200 600,234') + arc('a5', 'M640,300 Q360,440 112,336'))
    steps = [
        dict(t='One listing goes to every portal', d='The agent prepares the listing once in Optima CRM and publishes it to the portals.', dur=4600, room=250,
             a=[[200, 'cls', 'agent', 'lit', 1], [500, 'arc', 'a1', 1], [500, 'fly', 'fList', 112, 336, 560, 125], [1900, 'chip', 'cL', 'ok', 'Live'],
                [2300, 'tile', 'p0', 'ok', 'Live'], [2700, 'tile', 'p1', 'ok', 'Live'], [3100, 'tile', 'p2', 'ok', 'Live'], [3300, 'arc', 'a1', 0], [3300, 'cls', 'agent', 'lit', 0]],
             e=[['chip', 'cL', 'ok', 'Live'], ['tile', 'p0', 'ok', 'Live'], ['tile', 'p1', 'ok', 'Live'], ['tile', 'p2', 'ok', 'Live']]),
        dict(t='A buyer asks, views and makes an offer', d='Her inquiry, the viewing and her offer all sit on the same deal.', dur=5000, room=820,
             a=[[200, 'cls', 'buyer', 'lit', 1], [500, 'arc', 'a2', 1], [500, 'fly', 'fView', 912, 336, 605, 234], [1900, 'chip', 'cDl', 'info', 'Viewing booked'],
                [2600, 'fly', 'fOffer', 912, 336, 605, 234], [4000, 'chip', 'cDl', 'info', 'Offer received'], [4200, 'arc', 'a2', 0], [4300, 'cls', 'buyer', 'lit', 0]],
             e=[['chip', 'cDl', 'info', 'Offer received']]),
        dict(t='The deal is sent for approval', d='The agent sends the agreed deal to the team leader. Nothing goes out before it is approved.', dur=4200, room=300,
             a=[[300, 'cls', 'agent', 'lit', 1], [500, 'arc', 'a3', 1], [500, 'fly', 'fDeal', 112, 336, 605, 234], [1900, 'chip', 'cDl', 'info', 'Pending approval'],
                [2200, 'cls', 'mgr', 'alert', 1], [2400, 'arc', 'a3', 0], [2600, 'cls', 'agent', 'lit', 0]],
             e=[['chip', 'cDl', 'info', 'Pending approval'], ['cls', 'mgr', 'alert', 1]]),
        dict(t='The team leader approves it', d='One tap on the tablet, and the deal moves on with the approval recorded.', dur=3800, room=250,
             a=[[400, 'tap', 'mgr'], [600, 'arc', 'a4', 1], [1200, 'chip', 'cDl', 'ok', 'Approved'], [1200, 'cls', 'mgr', 'alert', 0], [1500, 'cls', 'mgr', 'nod', 1], [2200, 'arc', 'a4', 0]],
             e=[['chip', 'cDl', 'ok', 'Approved']]),
        dict(t='Finance raises the commission', d='Finance raises the commission invoice and records the agent’s share. Each role sees only its own part.', dur=5200, room=700,
             a=[[300, 'tap', 'fin'], [800, 'chip', 'cC', 'info', 'Invoiced'], [2000, 'chip', 'cC', 'ok', 'Paid'], [2400, 'arc', 'a5', 1],
                [2400, 'fly', 'fCoin', 605, 300, 112, 336, 1600], [3800, 'chip', 'cS', 'ok', 'Recorded'], [3800, 'cls', 'agent', 'nod', 1], [4000, 'arc', 'a5', 0]],
             e=[['chip', 'cC', 'ok', 'Paid'], ['chip', 'cS', 'ok', 'Recorded']]),
    ]
    return dict(svg=svg(body, people, fly, arcs, 'Illustration: an agent, a team leader, finance and a buyer, linked by Optima CRM'),
                steps=steps, reset=[], note='Example: the listing and the people are made up.')


# ---------- Developers ----------
def developer():
    body = rooms([(0, 360, 'Sales gallery', '#EEE6DA'), (372, 830, 'Optima CRM', '#F8F3EB'), (842, 1200, 'Finance', '#F1E8DB')], 'dp')
    body += art(36, 96, 170, 112, 'tower-cranes.webp')
    body += ('<g><rect x="132" y="372" width="100" height="10" rx="3" fill="#C2AD8E"/><rect x="176" y="382" width="12" height="88" fill="#B39C7B"/>'
             '<path d="M142,372 V312 h18 v60 M166,372 V286 h22 v86 M194,372 V322 h16 v50 M214,372 V300 h12 v72" fill="#D9CDEF" stroke="#B9A8D9"/></g>')
    body += screen(384, 72, 360, 324, 'Optima CRM', 'Tower A')
    body += label(404, 126, 'Units by floor')
    cells = ''
    for r in range(4):
        for c in range(8):
            n = r * 8 + c
            st = 'sold' if n in (2, 5, 11, 20, 29) else ('res' if n in (7, 15, 24) else 'av')
            k = ' data-k="u1204"' if (r, c) == (1, 4) else ''
            cells += '<rect class="u %s"%s x="%d" y="%d" width="34" height="20" rx="4"/>' % (st, k, 404 + c * 40, 136 + r * 26)
    body += '<g class="units">%s</g>' % cells
    body += '<text class="uk" x="581" y="176" text-anchor="middle">1204</text>'
    body += label(404, 266, 'Unit 1204') + chip('cU', 598, 250, 128) + label(404, 298, 'SPA') + chip('cP', 598, 282, 128)
    body += label(404, 330, 'Payment plan')
    body += ''.join(tile('i%d' % n, 404 + n * 80, 340, 74, t, 'Due', 40, hidden=False) for n, t in enumerate(['Booking', 'Instalment', 'Instalment', 'Handover']))
    body += window(990, 92, 150, 210) + desk(870, 1010)
    body += '<g><rect x="890" y="362" width="44" height="30" rx="3" fill="#2B2F3A"/><rect x="893" y="365" width="38" height="24" rx="2" fill="#EAF1FB"/></g>'
    bro = dict(P.CAST['broker'], R='hang')
    people = P.person(bro, 86, k='broker', label='Broker') + P.cast('abaya', 280, k='buyer', label='Buyer')
    people += P.cast('sales', 792, k='sales', label='Sales') + P.cast('finance', 1080, k='fin', label='Finance')
    fly = card('fOffer', 'Sales offer') + card('fRes', 'Reserve 1204') + flyer('fSpa', DOC) + flyer('fBack', DOC) + flyer('fCoin', COIN)
    arcs = (arc('a2', 'M792,330 Q520,420 292,336') + arc('a3', 'M292,336 Q420,180 581,172') + arc('a4', 'M662,293 Q500,420 292,336')
            + arc('a5', 'M1080,330 Q840,420 600,360') + arc('a6', 'M600,360 Q360,440 86,330'))
    steps = [
        dict(t='A broker brings a buyer', d='The broker and the buyer pick a unit on the live board, so nobody offers a unit that has gone.', dur=4000, room=180,
             a=[[300, 'cls', 'broker', 'up', 1], [700, 'cls', 'u1204', 'focus', 1], [1000, 'cls', 'buyer', 'nod', 1], [2800, 'cls', 'broker', 'up', 0]],
             e=[['cls', 'u1204', 'focus', 1]]),
        dict(t='A sales offer is made', d='Sales sends the offer for that unit, and it is saved on the unit and the buyer.', dur=4000, room=520,
             a=[[300, 'tap', 'sales'], [500, 'arc', 'a2', 1], [500, 'fly', 'fOffer', 792, 330, 292, 336], [1900, 'chip', 'cU', 'info', 'Offer sent'],
                [2000, 'cls', 'buyer', 'lit', 1], [2400, 'arc', 'a2', 0]],
             e=[['chip', 'cU', 'info', 'Offer sent'], ['cls', 'buyer', 'lit', 1]]),
        dict(t='The reservation locks the unit', d='Once reserved, the unit shows as reserved for everyone, brokers included.', dur=4200, room=520,
             a=[[300, 'arc', 'a3', 1], [300, 'fly', 'fRes', 292, 336, 581, 172], [1700, 'unit', 'u1204', 'res'], [1700, 'chip', 'cU', 'res', 'Reserved'],
                [2100, 'arc', 'a3', 0], [2300, 'cls', 'buyer', 'lit', 0]],
             e=[['unit', 'u1204', 'res'], ['chip', 'cU', 'res', 'Reserved']]),
        dict(t='The SPA comes from the reservation', d='The SPA is prepared from the reservation, signed, and the unit moves to sold.', dur=4800, room=360,
             a=[[300, 'arc', 'a4', 1], [300, 'fly', 'fSpa', 662, 293, 292, 336], [1500, 'chip', 'cP', 'info', 'Sent'], [1900, 'cls', 'buyer', 'nod', 1],
                [2300, 'fly', 'fBack', 292, 336, 662, 293], [3600, 'chip', 'cP', 'ok', 'Signed'], [3600, 'unit', 'u1204', 'sold'], [3600, 'chip', 'cU', 'ok', 'Sold'], [3800, 'arc', 'a4', 0]],
             e=[['chip', 'cP', 'ok', 'Signed'], ['unit', 'u1204', 'sold'], ['chip', 'cU', 'ok', 'Sold']]),
        dict(t='Instalments and the broker’s commission', d='Each instalment of the payment plan is invoiced and tracked, and the broker’s commission follows the sale.', dur=6200, room=900,
             a=[[300, 'tap', 'fin'], [500, 'arc', 'a5', 1], [700, 'tile', 'i0', 'info', 'Invoiced'], [1500, 'tile', 'i0', 'ok', 'Paid'], [2200, 'tile', 'i1', 'info', 'Invoiced'],
                [2400, 'arc', 'a5', 0], [3200, 'arc', 'a6', 1], [3200, 'fly', 'fCoin', 600, 360, 86, 330, 1600], [4700, 'cls', 'broker', 'nod', 1], [4800, 'arc', 'a6', 0]],
             e=[['tile', 'i0', 'ok', 'Paid'], ['tile', 'i1', 'info', 'Invoiced']]),
    ]
    return dict(svg=svg(body, people, fly, arcs, 'Illustration: a broker and a buyer, sales and finance, linked by Optima CRM and a live board of units'),
                steps=steps, reset=[], note='Example: the tower, unit and people are made up.')


SCENES = {'lead-management': lead, 'brokerage-platform': brokerage, 'property-management': pm, 'developer-platform': developer}


def section(k, title, sub):
    s = SCENES[k]()
    steps = ''.join('<li><button type="button" data-i="%d"><b>%s</b><span>%s</span><i></i></button></li>' % (i, st['t'], st['d']) for i, st in enumerate(s['steps']))
    data = json.dumps({'steps': [{x: st[x] for x in ('dur', 'room', 'a', 'e')} for st in s['steps']], 'reset': s['reset']}, separators=(',', ':'))
    return '''<section class="sec hh">
  <div class="wrap">
    <div class="sec-h"><div><p class="eb">Hand to hand</p><h2 class="h2">%s</h2></div><p class="lead">%s</p></div>
    <div class="hh-st" data-scene>
      <div class="hh-sc">%s</div>
      <ol class="hh-steps">%s</ol>
      <div class="hh-ctl"><button type="button" class="hh-pp" aria-pressed="false">Pause</button><p>%s</p></div>
      <script type="application/json" class="hh-data">%s</script>
    </div>
  </div>
</section>
''' % (title, sub, s['svg'], steps, s['note'], data)
