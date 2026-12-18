"""Illustrated people for V4: front view, feet at (0,0), about 232 units tall, faceless.

Every limb is drawn from its own pivot so CSS can move it:
  .lgL / .lgR  legs (pivot at the hip)      .arL / .arR  arms (pivot at the shoulder)
  .arE         the arm holding a phone to the ear (shown with .call)
  .hd          head (pivot at the neck)
Classes the scene engine sets on a person: giveL, giveR, up, call, lit, tap, nod, walk, alert.
"""

INK = '#1A1B27'


def shade(hexc, f=0.82):
    h = hexc.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return '#%02X%02X%02X' % (min(255, int(r * f)), min(255, int(g * f)), min(255, int(b * f)))


TORSO = 'M-25,-178 C-30,-172 -31,-160 -29,-150 L-24,-104 Q0,-99 24,-104 L29,-150 C31,-160 30,-172 25,-178 Q0,-185 -25,-178Z'
TORSO_SHADE = 'M2,-183 Q14,-182 25,-178 C30,-172 31,-160 29,-150 L24,-104 Q12,-101 2,-100Z'
TORSO_HI = 'M-4,-183 Q-15,-182 -25,-178 C-30,-172 -31,-160 -29,-150 L-27,-130 Q-18,-150 -4,-176Z'
BLAZER = 'M-25,-178 C-30,-172 -31,-160 -29,-150 L-26,-97 Q0,-92 26,-97 L29,-150 C31,-160 30,-172 25,-178 Q0,-185 -25,-178Z'
ROBE = 'M-25,-178 C-30,-172 -31,-160 -29,-150 L-28,-70 L-31,-9 Q0,-3 31,-9 L28,-70 L29,-150 C31,-160 30,-172 25,-178 Q0,-185 -25,-178Z'
ABAYA = 'M-25,-178 C-30,-172 -31,-160 -29,-150 L-30,-70 L-36,-8 Q0,-1 36,-8 L30,-70 L29,-150 C31,-160 30,-172 25,-178 Q0,-185 -25,-178Z'
ROBE_SHADE = 'M2,-183 Q14,-182 25,-178 C30,-172 31,-160 29,-150 L28,-70 L31,-9 Q16,-6 2,-5Z'


def phone_at(x, y):
    return ('<g class="phone"><rect x="%s" y="%s" width="11" height="19" rx="2.5" fill="#1A1B27"/>'
            '<rect class="phs" x="%s" y="%s" width="8" height="14" rx="1.5" fill="#CFC6E6"/></g>' % (x - 5.5, y - 13, x - 4, y - 11.5))


PROPS = {
    'tablet': ('<g class="tab"><rect x="-17" y="-142" width="34" height="25" rx="3.5" fill="#1A1B27"/>'
               '<rect class="tabs" x="-14" y="-139" width="28" height="19" rx="2" fill="#EFEAF8"/>'
               '<rect x="-14" y="-139" width="28" height="5" rx="2" fill="#5E35B1"/>'
               '<circle class="tabd" cx="9" cy="-125" r="3.2" fill="#C0392B" opacity="0"/></g>'),
    'laptop': ('<g class="tab"><rect x="-24" y="-146" width="48" height="31" rx="3" fill="#2B2F3A"/>'
               '<rect class="tabs" x="-21" y="-143" width="42" height="25" rx="2" fill="#EAF1FB"/>'
               '<rect x="-17" y="-139" width="22" height="3" rx="1.5" fill="#4A78B5"/><rect x="-17" y="-133" width="30" height="3" rx="1.5" fill="#C9D6E8"/>'
               '<rect x="-17" y="-127" width="26" height="3" rx="1.5" fill="#C9D6E8"/><circle class="tabd" cx="16" cy="-122" r="3.2" fill="#C0392B" opacity="0"/></g>'),
    'folder': ('<g><rect x="-16" y="-142" width="32" height="24" rx="2.5" fill="#E0A43B"/>'
               '<rect x="-16" y="-146" width="14" height="6" rx="2" fill="#E0A43B"/><rect x="-12" y="-138" width="24" height="2.5" rx="1" fill="#F6D9A1"/></g>'),
    'doc': ('<g><rect x="-12" y="-146" width="24" height="30" rx="2" fill="#fff" stroke="#D3C3AA"/>'
            '<path d="M-7,-139 H7 M-7,-134 H7 M-7,-129 H3" stroke="#C9BFAF" stroke-width="1.6"/></g>'),
}


def leg(side, trouser, shoe):
    s = -1 if side == 'L' else 1
    return ('<g transform="translate(%d,-108)"><g class="lg lg%s">'
            '<path d="M0,0 L%d,98" stroke="%s" stroke-width="17.5" stroke-linecap="round" fill="none"/>'
            '<path d="M%s,8 L%s,90" stroke="%s" stroke-width="1.2" opacity=".45" fill="none"/>'
            '<path d="M%s,104 C%s,96 %s,95 %s,98 L%s,104Z" fill="%s"/><ellipse cx="%s" cy="102.5" rx="11.5" ry="5.2" fill="%s"/>'
            '<ellipse cx="%s" cy="100.5" rx="4.5" ry="1.4" fill="#fff" opacity=".25"/></g></g>'
            % (9 * s, side, s, trouser, 2.5 * s, 3 * s, shade(trouser, 1.3), -8 + 3 * s, -6 + 3 * s, 8 + 3 * s, 10 + 3 * s, 12 + 3 * s, shoe,
               3 * s, shoe, 3 * s - 3))


def arm(side, sleeve, skin, pose='hang', short=False, extra='', phone=False, cls=None):
    s = -1 if side == 'L' else 1
    if pose == 'hold':
        up, fo, hx, hy = 'M0,0 Q%d,16 %d,29' % (6 * s, 7 * s), 'M%d,29 Q%d,42 %d,44' % (7 * s, 3 * s, -11 * s), -13 * s, 45
    elif pose == 'ear':
        up, fo, hx, hy = 'M0,0 Q%d,16 %d,26' % (10 * s, 13 * s), 'M%d,26 Q%d,-4 %d,-27' % (13 * s, 9 * s, -7 * s), -7 * s, -29
    else:
        up, fo, hx, hy = 'M0,0 Q%d,18 %d,34' % (3 * s, 5 * s), 'M%d,34 Q%d,52 %d,68' % (5 * s, 7 * s, 6 * s), 6 * s, 72
    out = shade(sleeve, .82)
    if short:
        body = ('<path d="%s" stroke="%s" stroke-width="15" stroke-linecap="round"/><path d="%s" stroke="%s" stroke-width="10.5" stroke-linecap="round"/>'
                '<path d="%s" stroke="%s" stroke-width="13.5" stroke-linecap="round"/>' % (up, out, fo, skin, up, sleeve))
        body += '<path d="%s" stroke="#000" stroke-width="4" opacity=".07" stroke-linecap="round" transform="translate(%s,0)"/>' % (fo, 2 * s)
    else:
        body = ('<path d="%s" stroke="%s" stroke-width="15.5" stroke-linecap="round"/><path d="%s" stroke="%s" stroke-width="13.5" stroke-linecap="round"/>'
                '<path d="%s" stroke="%s" stroke-width="13.5" stroke-linecap="round"/><path d="%s" stroke="%s" stroke-width="11.5" stroke-linecap="round"/>'
                '<path d="%s" stroke="#fff" stroke-width="3" opacity=".08" stroke-linecap="round" transform="translate(%s,0)"/>'
                % (up, out, fo, out, up, sleeve, fo, sleeve, up, -3 * s))
    hand = ('<ellipse cx="%s" cy="%s" rx="6" ry="6.8" fill="%s"/><ellipse cx="%s" cy="%s" rx="2.4" ry="3.6" fill="%s" transform="rotate(%d %s %s)"/>'
            % (hx, hy, skin, hx - 4.5 * s, hy - 2, shade(skin, .9), -25 * s, hx - 4.5 * s, hy - 2))
    ph = ''
    if phone:
        ph = phone_at(hx, hy) if pose != 'ear' else '<g transform="translate(%d,%d) rotate(%d)">%s</g>' % (hx, hy, -12 * s, phone_at(0, 6))
    return ('<g transform="translate(%d,-172)"><g class="ar %s"><g fill="none">%s</g>%s%s%s</g></g>'
            % (25 * s, cls or 'ar' + side, body, hand, ph, extra))


FACE = 'M0,-41 C9.5,-41 15.5,-34 15.5,-23 C15.5,-12 10.5,-3 0,-1 C-10.5,-3 -15.5,-12 -15.5,-23 C-15.5,-34 -9.5,-41 0,-41Z'
FACE_SH = 'M3,-41 C10,-40 15.5,-34 15.5,-23 C15.5,-12 10.5,-3 0,-1 C6,-5 10,-13 10,-23 C10,-32 7,-38 3,-41Z'


def features(o, brow):
    """Eyes, brows, nose and mouth: small and simple, so a face reads at a glance."""
    skin, fem = o['skin'], o.get('fem')
    out = ''
    for s in (-1, 1):
        out += ('<ellipse cx="%s" cy="-22" rx="1.8" ry="2.2" fill="#2A1F1A"/><circle cx="%s" cy="-22.8" r=".6" fill="#fff"/>'
                % (5.6 * s, 5.6 * s - .5))
        out += ('<path d="M%s,-27.4 Q%s,-29.8 %s,-28" stroke="%s" stroke-width="1.7" fill="none" stroke-linecap="round"/>'
                % (9.2 * s, 5.8 * s, 2.4 * s, brow))
    out += '<path d="M.6,-21 Q-1.6,-15.2 .6,-13.8" stroke="%s" stroke-width="1.3" fill="none" stroke-linecap="round"/>' % shade(skin, .7)
    if fem:
        out += ('<ellipse cx="-8.5" cy="-13" rx="3.2" ry="1.9" fill="#E07A7A" opacity=".2"/><ellipse cx="8.5" cy="-13" rx="3.2" ry="1.9" fill="#E07A7A" opacity=".2"/>'
                '<path d="M-3.8,-8.9 Q0,-5.6 3.8,-8.9 Q0,-7.4 -3.8,-8.9Z" fill="#B65A68"/>')
    else:
        out += '<path d="M-3.6,-8.6 Q0,-6.4 3.6,-8.6" stroke="%s" stroke-width="1.5" fill="none" stroke-linecap="round"/>' % ('#E9C9B8' if o.get('beard') else '#8B4A3B')
    return out


def head(o):
    skin, hair, st = o['skin'], o.get('hair', '#2A211C'), o.get('hs', 'short')
    face = '<path d="%s" fill="%s"/><path d="%s" fill="#000" opacity=".09"/>' % (FACE, skin, FACE_SH)
    ears = ''.join('<ellipse cx="%s" cy="-21" rx="3.2" ry="5.2" fill="%s"/><ellipse cx="%s" cy="-21" rx="1.3" ry="2.8" fill="%s"/>'
                   % (15.3 * s, skin, 15.6 * s, shade(skin, .8)) for s in (-1, 1))
    hl = shade(hair, 1.9) if hair else '#fff'
    short = ('<path d="M-16,-21 C-17,-36 -11,-45.5 0,-45.5 C11,-45.5 17,-36 16,-21 C15,-29 13,-33.5 9,-35.5 C4,-37.5 -5,-37.5 -10,-34.5 C-13,-32.5 -15,-28 -16,-21Z" fill="%s"/>'
             '<path d="M-8,-42 Q0,-44.6 8,-42" stroke="%s" stroke-width="1.6" fill="none" opacity=".35" stroke-linecap="round"/>' % (hair, hl))
    beard = ''
    if o.get('beard'):
        beard = ('<path d="M-14.8,-20 C-14.5,-8 -8,-1.2 0,-.8 C8,-1.2 14.5,-8 14.8,-20 C12.5,-13 9,-10.5 0,-10.6 C-9,-10.5 -12.5,-13 -14.8,-20Z" fill="%s"/>'
                 '<path d="M-6,-10.9 Q0,-13.2 6,-10.9 Q0,-9.8 -6,-10.9Z" fill="%s"/>' % (hair, hair))
    elif o.get('stubble'):
        beard = '<path d="M-14.8,-20 C-14.5,-8 -8,-1.2 0,-.8 C8,-1.2 14.5,-8 14.8,-20 C12.5,-13 9,-10.5 0,-10.6 C-9,-10.5 -12.5,-13 -14.8,-20Z" fill="%s" opacity=".35"/>' % hair
    ring = '<circle cx="-15" cy="-13.5" r="1.9" fill="#E0A43B"/><circle cx="15" cy="-13.5" r="1.9" fill="#E0A43B"/>'
    brow = shade(hair, .9) if st not in ('shayla', 'hijab', 'ghutra') else '#2A211C'
    feat = features(o, brow)
    if st == 'bun':
        return ('<ellipse cx="0" cy="-22" rx="18" ry="21.5" fill="%s"/><circle cx="0" cy="-45" r="9" fill="%s"/>' % (hair, hair) + face + feat +
                '<path d="M-16,-21 C-17,-37 -9,-44.5 1,-43.5 C12,-42.5 17,-35 16,-21 C13,-31 8,-35.5 1,-35.5 C-6,-34.5 -12,-30 -16,-21Z" fill="%s"/>' % hair +
                '<path d="M-3,-49 Q2,-52 6,-48" stroke="%s" stroke-width="1.5" fill="none" opacity=".35"/>' % hl + ring)
    if st == 'long':
        return ('<path d="M-19.5,-24 C-21.5,-40 -12,-48.5 0,-48.5 C12,-48.5 21.5,-40 19.5,-24 L21.5,9 C15,15 9,14 5,9 L-5,9 C-9,14 -15,15 -21.5,9Z" fill="%s"/>' % hair + face + feat +
                '<path d="M-16.5,-19 C-17.5,-38 -8,-44.5 2,-44.5 C13,-44.5 17.5,-36 16.5,-20 C14,-28 10,-34 3,-35.5 C-3,-33.5 -10,-28.5 -16.5,-19Z" fill="%s"/>' % hair +
                '<path d="M-6,-42 Q4,-46 11,-40" stroke="%s" stroke-width="1.6" fill="none" opacity=".35"/>' % hl + ring)
    if st == 'bob':
        return ('<path d="M-19,-22 C-20.5,-41 -11,-47.5 0,-47.5 C11,-47.5 20.5,-41 19,-22 L18.5,-4 C13,0 8,-1 4,-3 L-4,-3 C-8,-1 -13,0 -18.5,-4Z" fill="%s"/>' % hair + face + feat +
                '<path d="M-16,-22 C-16.5,-40 -6,-44.5 2,-44 C12,-43.5 16.5,-37 16,-22 C11,-29 5,-31.5 -3,-31 C-10,-30.5 -14,-27 -16,-22Z" fill="%s"/>' % hair)
    if st in ('shayla', 'hijab'):
        c = o.get('hc', '#1C1B20')
        return ('<path d="M-22,-34 C-14,-55 14,-55 22,-34 L28,10 C10,19 -10,19 -28,10Z" fill="%s"/>' % c + face + feat +
                '<path d="M-17.5,-21 C-19,-44 -9,-49 0,-49 C9,-49 19,-44 17.5,-21 C15,-33 9,-37.5 0,-37.5 C-9,-37.5 -15,-33 -17.5,-21Z" fill="%s"/>' % c +
                '<path d="M-16,-15 C-12,4 12,4 16,-15 L18.5,3 C6,14 -6,14 -18.5,3Z" fill="%s"/>' % c +
                '<path d="M-16.8,-21 Q-16,-12 -14.5,-9 M16.8,-21 Q16,-12 14.5,-9" stroke="%s" stroke-width="3.2" fill="none"/>' % c +
                '<path d="M-10,-46 Q0,-50 10,-46" stroke="#fff" stroke-width="1.5" fill="none" opacity=".12"/>')
    if st == 'ghutra':
        return ('<path d="M-21,-40 C-14,-52 14,-52 21,-40 L28,7 L11,11 L0,3 L-11,11 L-28,7Z" fill="#FBFBF8" stroke="#E3DFD6"/>' + face + beard + feat +
                '<path d="M-17.5,-24 C-18.5,-47 -9,-50 0,-50 C9,-50 18.5,-47 17.5,-24 C11,-33 -11,-33 -17.5,-24Z" fill="#FBFBF8" stroke="#E3DFD6"/>'
                '<ellipse cx="0" cy="-41" rx="17" ry="4.6" fill="none" stroke="#1C1C1C" stroke-width="3.6"/>'
                '<path d="M-14,-36 Q0,-39.5 14,-36" stroke="#E3DFD6" stroke-width="1" fill="none"/>')
    if st == 'cap':
        cc = o.get('hc', '#E5813A')
        return (ears + face + beard + feat + short +
                '<path d="M-16.5,-26 C-16.5,-40 -9,-47 0,-47 C9,-47 16.5,-40 16.5,-26Z" fill="%s"/>' % cc +
                '<path d="M-17.5,-27 Q0,-21 17.5,-27 L17.5,-23 Q0,-16 -17.5,-23Z" fill="%s"/>' % shade(cc, .82) +
                '<path d="M-4,-45 Q0,-46.5 4,-45" stroke="#fff" stroke-width="1.4" fill="none" opacity=".3"/>')
    return ears + face + beard + feat + short


def person(o, x, y=470, k='', scale=1, label='', cls=''):
    """o: skin, hair, hs (hair style), top (shirt|blazer|polo|robe|abaya|overalls), tc (top colour), ic (inner),
    bc (bottom), shoe, L/R arm poses, short sleeves, phone ('L'/'R'), prop (tablet|laptop|folder|doc), ear (True adds a call arm)."""
    skin = o['skin']
    top, tc = o.get('top', 'shirt'), o.get('tc', '#4A78B5')
    bc, shoe = o.get('bc', '#2E3A55'), o.get('shoe', '#2B2B2B')
    out = ['<ellipse cx="0" cy="2" rx="40" ry="7" fill="%s" opacity=".07"/><ellipse cx="0" cy="2" rx="26" ry="4.5" fill="%s" opacity=".10"/>' % (INK, INK)]
    if top == 'robe':
        out.append('<ellipse cx="-10" cy="-3" rx="10" ry="4.5" fill="#5B3F2C"/><ellipse cx="10" cy="-3" rx="10" ry="4.5" fill="#5B3F2C"/>')
    elif top == 'abaya':
        out.append('<ellipse cx="-9" cy="-3" rx="9" ry="4.5" fill="#111"/><ellipse cx="9" cy="-3" rx="9" ry="4.5" fill="#111"/>')
    else:
        out.append(leg('L', bc, shoe) + leg('R', bc, shoe))
    out.append('<rect x="-6" y="-194" width="12" height="18" rx="3" fill="%s"/>' % shade(skin, .86))
    if top == 'robe':
        out.append('<path d="%s" fill="#F8F7F3" stroke="#DCD7CC"/><path d="%s" fill="#000" opacity=".05"/>' % (ROBE, ROBE_SHADE) +
                   '<path d="M-7,-180 Q0,-173 7,-180" stroke="#D6D0C3" stroke-width="1.5" fill="none"/><path d="M0,-176 L0,-146" stroke="#E2DED4" stroke-width="2"/>'
                   '<path d="M2,-176 L3,-152" stroke="#C9C1B0" stroke-width="1.4"/><ellipse cx="3" cy="-149" rx="2" ry="4" fill="#C9C1B0"/>')
        sleeve = '#F4F2EC'
    elif top == 'abaya':
        out.append('<path d="%s" fill="#1F1E24"/><path d="%s" fill="#fff" opacity=".05"/>' % (ABAYA, ROBE_SHADE) +
                   '<path d="M-3,-178 L-3,-20" stroke="#34323C" stroke-width="1.5"/>')
        sleeve = '#26252C'
    elif top == 'blazer':
        out.append('<path d="%s" fill="%s"/><path d="%s" fill="#000" opacity=".10"/>' % (BLAZER, tc, TORSO_SHADE) +
                   '<path d="M-10,-181 L0,-152 L10,-181Z" fill="%s"/>' % o.get('ic', '#F3E9DC') +
                   '<path d="M-10,-181 L-17,-171 L-7,-150 L-2,-151Z M10,-181 L17,-171 L7,-150 L2,-151Z" fill="%s"/>' % shade(tc, .84) +
                   '<path d="%s" fill="#fff" opacity=".07"/>' % TORSO_HI +
                   '<path d="M14,-142 L22,-142" stroke="%s" stroke-width="1.5"/>' % shade(tc, .7) +
                   '<circle cx="0" cy="-128" r="1.8" fill="%s"/>' % o.get('btn', '#E0A43B'))
        sleeve = tc
    elif top == 'overalls':
        oc = tc
        out.append('<path d="%s" fill="#8E949C"/><rect x="-16" y="-160" width="32" height="58" rx="4" fill="%s"/>' % (TORSO, oc) +
                   '<path d="M-24,-104 L-26,-122 L26,-122 L24,-104 Q0,-99 -24,-104Z" fill="%s"/><path d="%s" fill="#000" opacity=".10"/>' % (oc, TORSO_SHADE) +
                   '<path d="M-19,-179 L-13,-158 M19,-179 L13,-158" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % oc +
                   '<rect x="-8" y="-150" width="16" height="11" rx="2" fill="%s"/>' % shade(oc, .85))
        sleeve = '#8E949C'
    else:
        out.append('<path d="%s" fill="%s"/><path d="%s" fill="#000" opacity=".10"/><path d="%s" fill="#fff" opacity=".08"/>' % (TORSO, tc, TORSO_SHADE, TORSO_HI))
        if top == 'polo':
            out.append('<path d="M-9,-181 L-3,-171 L0,-178Z M9,-181 L3,-171 L0,-178Z" fill="%s"/><path d="M0,-178 L0,-160" stroke="%s" stroke-width="1.6"/>'
                       '<circle cx="0" cy="-172" r="1.2" fill="%s"/><circle cx="0" cy="-165" r="1.2" fill="%s"/>'
                       '<rect x="8" y="-160" width="10" height="9" rx="1.5" fill="none" stroke="%s" stroke-width="1.2"/>' % (shade(tc, .8), shade(tc, .75), shade(tc, .7), shade(tc, .7), shade(tc, .82)))
        else:
            out.append('<path d="M-9,-180 Q0,-166 9,-180" stroke="%s" stroke-width="2" fill="%s"/>' % (shade(tc, .75), shade(o['skin'], .92)))
            out.append('<path d="M-12,-150 Q0,-146 12,-150 M-14,-128 Q0,-124 14,-128" stroke="%s" stroke-width="1.2" fill="none" opacity=".5"/>' % shade(tc, .8))
        if not o.get('fem'):
            out.append('<path d="M-24,-108 Q0,-103 24,-108 L24,-104 Q0,-99 -24,-104Z" fill="%s"/><rect x="-3.5" y="-108" width="7" height="5" rx="1" fill="#C9A227"/>' % shade(o.get('bc', '#333'), .6))
        sleeve = tc
    out.append('<g transform="translate(0,-188)"><g class="hd">%s</g></g>' % head(o))
    prop = PROPS.get(o.get('prop', ''), '')
    out.append(prop)
    ph = o.get('phone', '')
    shrt = o.get('short', False)
    extraL = o.get('extraL', '')
    extraR = o.get('extraR', '')
    out.append(arm('L', sleeve, skin, o.get('L', 'hang'), shrt, extraL, ph == 'L'))
    out.append(arm('R', sleeve, skin, o.get('R', 'hang'), shrt, extraR, ph == 'R'))
    if o.get('ear'):
        out.append(arm('R', sleeve, skin, 'ear', False, '', True, cls='arE'))
    sc = '' if scale == 1 else ' scale(%s)' % scale
    lab = ''
    if label:
        lab = ('<g class="who"><rect x="-%d" y="14" width="%d" height="22" rx="11" fill="#fff" stroke="#E2D5C1"/>'
               '<text x="0" y="29" text-anchor="middle">%s</text></g>' % (len(label) * 3.6 + 12, len(label) * 7.2 + 24, label))
    return ('<g transform="translate(%s,%s)%s"><g class="pp%s" data-k="%s">%s%s</g></g>' % (x, y, sc, ' ' + cls if cls else '', k, ''.join(out), lab))


TOOLBOX = ('<g><path d="M-6,74 q5,-8 10,0" stroke="#3B3B3B" stroke-width="2.5" fill="none"/>'
           '<rect x="-15" y="74" width="30" height="19" rx="3" fill="#B8352B"/><rect x="-15" y="80" width="30" height="3" fill="#8E281F"/></g>')
WRENCH = ('<g class="wr"><path d="M6,68 L6,84" stroke="#8A9099" stroke-width="4" stroke-linecap="round"/>'
          '<circle cx="6" cy="86" r="4.5" fill="none" stroke="#8A9099" stroke-width="3"/></g>')
BAG = '<g><path d="M-8,70 q8,-12 16,0" stroke="#7A4E2D" stroke-width="2.5" fill="none"/><rect x="-11" y="70" width="22" height="18" rx="4" fill="#9C6A43"/></g>'

CAST = {
    'owner': dict(skin='#C79872', hair='#2A211C', hs='ghutra', beard=True, top='robe', L='hold', phone='L'),
    'pm': dict(fem=True, skin='#EBC3A4', hair='#3B2A22', hs='bun', top='blazer', tc='#2B2F4A', bc='#2B2F4A', shoe='#1A1A1A', L='hold', R='hold', prop='tablet'),
    'tenant': dict(skin='#A87452', hair='#1E1A18', hs='short', stubble=True, top='polo', tc='#4A78B5', bc='#B9A27E', shoe='#3A2E25', short=True, R='hold', phone='R'),
    'tech': dict(skin='#8D5A3B', hair='#141110', hs='cap', top='overalls', tc='#E5813A', bc='#E5813A', shoe='#2B2B2B', short=True, extraL=TOOLBOX, extraR=WRENCH),
    'agent': dict(skin='#D8A784', hair='#2B2420', hs='short', top='blazer', tc='#3A3F4F', ic='#FFFFFF', btn='#3A3F4F', bc='#2C303C', shoe='#1A1A1A', R='hold', phone='R', ear=True),
    'buyer': dict(fem=True, skin='#E2B08E', hair='#5A3A28', hs='long', top='shirt', tc='#C76B7E', bc='#E9DFD0', shoe='#8A5A44', R='hold', phone='R', extraL=BAG),
    'abaya': dict(fem=True, skin='#C99A74', hs='shayla', top='abaya', R='hold', phone='R', extraL=BAG),
    'finance': dict(fem=True, skin='#E8BB98', hs='hijab', hc='#7D5A8C', top='blazer', tc='#CDBB9E', ic='#F5EFE6', btn='#7D5A8C', bc='#5B5148', shoe='#3A2E25', L='hold', R='hold', prop='laptop'),
    'broker': dict(skin='#B98463', hair='#231C18', hs='short', beard=True, top='blazer', tc='#24324F', ic='#E8EEF7', btn='#C9A227', bc='#24324F', shoe='#1A1A1A', L='hold', R='hold', prop='folder'),
    'marketing': dict(fem=True, skin='#F0C8A8', hair='#2E2522', hs='bob', top='shirt', tc='#E0A43B', bc='#3A3F55', shoe='#1A1A1A', L='hold', R='hold', prop='laptop'),
    'manager': dict(skin='#C68E6A', hair='#2A211C', hs='short', beard=True, top='blazer', tc='#4E3A6E', ic='#F3EEF9', btn='#E0A43B', bc='#2E2A3A', shoe='#1A1A1A', L='hold', R='hold', prop='tablet'),
    'sales': dict(fem=True, skin='#EBC3A4', hair='#6B3E2A', hs='bun', top='blazer', tc='#7A2E3E', ic='#F7E9EC', bc='#3A2B30', shoe='#1A1A1A', L='hold', R='hold', prop='doc'),
}


def cast(name, x, y=470, k='', scale=1, label=''):
    return person(CAST[name], x, y, k or name, scale, label)
