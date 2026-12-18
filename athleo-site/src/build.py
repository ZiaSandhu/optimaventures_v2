"""Builds the Athleo product site two ways:
   ../preview/index.html   one file with every page on # links (the shared artifact)
   ../dist/                one address per page for going live: /, /features/, /book-a-demo/
Every word comes from content.py. No app screens anywhere (Ali, 16 Dec 2026): photos and drawings only.
"""
import os, re, json, html, shutil, hashlib
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import content as C
import sys as _sys
_sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'legal'))
import legal as LG
import feature_art as FA

DOMAIN = os.environ.get('SITE_DOMAIN', 'https://goathleo.com')   # to confirm before launch
COMPANY = 'https://optimaventures.ae'
LEAD_URL = '/api/lead'   # our own server (server/server.js) sends the request to Optima CRM as a lead
TODAY = '2026-12-17'
E = html.escape

def ico(name, cls='ico'):
    return '<span class="%s" aria-hidden="true"><svg><use href="#i-%s"/></svg></span>' % (cls, name)

def wa_icon(): return '<svg class="wa" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-wa"/></svg>'

SIZES = {'football-aerial': (720, 1440), 'hero-pitch-night': (960, 1920)}

TILES = [img for _, img, _ in C.SPORTS['tiles']]
SIZES.update({k: (720, 1280) for k in TILES})
def photo(name, alt='', lazy=True, sizes='100vw', pos=''):
    a, b = SIZES.get(name, (960, 1920))
    return ('<img src="assets/photos/%s-%d.webp" srcset="assets/photos/%s-%d.webp %dw, assets/photos/%s-%d.webp %dw" sizes="%s" alt="%s"%s%s>'
            % (name, a, name, a, a, name, b, b, sizes, E(alt), ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"', ' style="object-position:%s"' % pos if pos else ''))

def head_block(sec_eb, h2, lead='', tag='h2', extra=''):
    return ('<div class="sec-h"><div><p class="eb">%s</p><%s class="h2">%s</%s></div>%s</div>'
            % (sec_eb, tag, h2, tag, ('<div><p class="lead">%s</p>%s</div>' % (lead, extra)) if lead or extra else ''))

# ---------- drawings for "Sound familiar?" (drawn, never a screenshot) ----------
F = 'font-family="Inter, system-ui, sans-serif"'
def t(x, y, s, size=18, w=500, fill='#0F172A', anchor='start'):
    return '<text x="%s" y="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s" %s>%s</text>' % (x, y, size, w, fill, anchor, F, E(s))

def chat_phone():
    msgs = list(zip(C.FAMILIAR['before'], ['15:02', '15:05', '15:20', '16:41']))
    g = ['<rect x="0" y="0" width="270" height="520" rx="34" fill="#16202E"/><rect x="12" y="12" width="246" height="496" rx="26" fill="#EDEAE3"/>',
         '<rect x="12" y="12" width="246" height="58" rx="26" fill="#DCE5D8"/><rect x="12" y="44" width="246" height="26" fill="#DCE5D8"/>',
         '<circle cx="44" cy="42" r="15" fill="#9FB3A3"/>', t(68, 38, 'Under 12 parents', 15, 700), t(68, 56, '41 messages unread', 12, 500, '#5B6B80')]
    y = 92
    for i, (m, tm) in enumerate(msgs):
        right = i % 2 == 1
        words = m.split(' '); lines = ['']
        for wd in words:
            if len((lines[-1] + ' ' + wd).strip()) > 22: lines.append(wd)
            else: lines[-1] = (lines[-1] + ' ' + wd).strip()
        h = 22 + 20 * len(lines) + 16
        x = 98 if right else 26
        g.append('<rect x="%d" y="%d" width="146" height="%d" rx="14" fill="%s"/>' % (x, y, h, '#D7F2C9' if right else '#FFFFFF'))
        for j, ln in enumerate(lines): g.append(t(x + 12, y + 26 + 20 * j, ln, 14, 500))
        g.append(t(x + 134, y + h - 10, tm, 11, 500, '#7A8797', 'end'))
        y += h + 12
    g.append('<rect x="26" y="%d" width="160" height="38" rx="14" fill="#fff"/>' % y + t(40, y + 25, 'Typing\u2026', 14, 500, '#7A8797'))
    return '<g>%s</g>' % ''.join(g)

def register():
    rows = [('Player 1', '\u2713', '?'), ('Player 2', '?', '\u2713'), ('Player 3', '\u2713', 'No'), ('Player 4', '?', '?')]
    g = ['<rect x="0" y="0" width="300" height="290" rx="6" fill="#FFFDF6" stroke="#D9D2BF"/>', '<rect x="110" y="-14" width="80" height="26" rx="6" fill="#9AA5B4"/>',
         t(22, 44, 'Attendance register', 19, 700), t(160, 78, 'Tue', 15, 700, '#5B6B80'), t(230, 78, 'Thu', 15, 700, '#5B6B80')]
    for i, (p, a, b) in enumerate(rows):
        y = 112 + i * 42
        g.append('<path d="M18 %d H282" stroke="#E6DFCB"/>' % (y + 12))
        g.append(t(22, y, p, 16, 500)); g.append(t(168, y, a, 18, 700, '#B42318' if a != '\u2713' else '#1F7A45', 'middle')); g.append(t(238, y, b, 18, 700, '#B42318' if b != '\u2713' else '#1F7A45', 'middle'))
    return '<g>%s</g>' % ''.join(g)

def note(lines, w=220, h=150, fill='#FCE588'):
    g = ['<rect x="0" y="0" width="%d" height="%d" fill="%s"/>' % (w, h, fill), '<rect x="%d" y="-10" width="70" height="22" fill="#fff" opacity=".55"/>' % (w / 2 - 35)]
    for i, ln in enumerate(lines): g.append(t(18, 40 + i * 28, ln, 19, 600, '#3D3300'))
    return '<g>%s</g>' % ''.join(g)

def sheet():
    g = ['<rect x="0" y="0" width="300" height="230" rx="4" fill="#fff" stroke="#CFD8D2"/>', '<rect x="0" y="0" width="300" height="40" rx="4" fill="#1F7A45"/>', t(16, 27, 'fees_september.xlsx', 15, 700, '#fff'),
         t(16, 72, 'Player', 15, 700, '#5B6B80'), t(220, 72, 'Paid?', 15, 700, '#5B6B80')]
    for i, (p, v) in enumerate([('Player 1', '?'), ('Player 2', 'No'), ('Player 3', '?'), ('Player 4', '?')]):
        y = 104 + i * 32
        g.append('<path d="M10 %d H290" stroke="#E2E8F0"/>' % (y + 10)); g.append(t(16, y, p, 15)); g.append(t(232, y, v, 16, 700, '#B42318', 'middle'))
    return '<g>%s</g>' % ''.join(g)

def envelope():
    return ('<g><rect x="0" y="0" width="240" height="140" rx="6" fill="#E8D9B5"/><path d="M0 6 L120 80 L240 6" fill="none" stroke="#C9B48A" stroke-width="3"/>'
            + t(120, 118, 'Tournament fees, cash', 16, 700, '#5C4A1E', 'middle') + '</g>')

def shot():
    return ('<g><rect x="0" y="0" width="200" height="230" rx="10" fill="#fff" stroke="#CFD8D2"/><rect x="14" y="14" width="172" height="120" rx="6" fill="#DCE3EA"/>'
            '<path d="M30 118 L80 70 L112 100 L140 80 L170 118Z" fill="#B7C3CF"/><circle cx="150" cy="44" r="12" fill="#B7C3CF"/>'
            + t(16, 166, 'Bank transfer', 15, 700) + t(16, 188, 'screenshot.jpg,', 15, 500) + t(16, 210, 'which player?', 15, 700, '#B42318') + '</g>')

def consent():
    return ('<g><rect x="0" y="0" width="210" height="250" rx="4" fill="#fff" stroke="#D9D2BF"/>' + t(16, 36, 'Consent form', 17, 700)
            + ''.join('<path d="M16 %d H194" stroke="#E6DFCB" stroke-width="6" stroke-linecap="round"/>' % (62 + i * 22) for i in range(5))
            + t(16, 200, 'Sign and return', 15, 600, '#B42318') + t(16, 222, 'by Friday', 15, 600, '#B42318') + '</g>')

def calm_phone():
    g = ['<rect x="0" y="0" width="270" height="520" rx="34" fill="#16202E"/><rect x="12" y="12" width="246" height="496" rx="26" fill="#F4F8F3"/>',
         '<image href="assets/athleo-mark.png" x="30" y="34" width="30" height="30"/>', t(68, 56, 'Your academy', 16, 700)]
    for i, (ic, a, b) in enumerate(C.FAMILIAR['after']):
        y = 92 + i * 98
        g.append('<rect x="26" y="%d" width="218" height="84" rx="16" fill="#fff" stroke="#DFE6E1"/>' % y)
        g.append('<circle cx="56" cy="%d" r="16" fill="#DCF5E6"/><path d="M48 %d l6 6 l11 -12" fill="none" stroke="#1F9D55" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % (y + 42, y + 42))
        g.append(t(84, y + 36, a, 15, 700))
        words = b.split(' '); lines = ['']
        for wd in words:
            if len((lines[-1] + ' ' + wd).strip()) > 17: lines.append(wd)
            else: lines[-1] = (lines[-1] + ' ' + wd).strip()
        for j, ln in enumerate(lines[:2]): g.append(t(84, y + 56 + 17 * j, ln, 13, 500, '#5B6B80'))
    return '<g>%s</g>' % ''.join(g)

def calm_laptop():
    g = ['<rect x="0" y="0" width="560" height="350" rx="18" fill="#16202E"/><rect x="14" y="14" width="532" height="322" rx="8" fill="#fff"/>',
         '<path d="M-40 350 H600 L572 380 H-12 Z" fill="#C9D1CC"/>', t(36, 50, 'This week', 18, 700)]
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    for i, d in enumerate(days):
        x = 36 + i * 84
        g.append(t(x, 84, d, 13, 700, '#5B6B80'))
        for j in range(3):
            y = 98 + j * 70
            on = (i + j) % 3 != 1
            g.append('<rect x="%d" y="%d" width="74" height="58" rx="10" fill="%s"/>' % (x, y, '#E3ECFF' if on and j != 2 else ('#DCF5E6' if on else '#F1F5F2')))
            if on: g.append('<rect x="%d" y="%d" width="44" height="7" rx="3.5" fill="%s"/><rect x="%d" y="%d" width="30" height="6" rx="3" fill="%s" opacity=".55"/>' % (x + 10, y + 16, '#1D4ED8' if j != 2 else '#1F9D55', x + 10, y + 32, '#1D4ED8' if j != 2 else '#1F9D55'))
    return '<g>%s</g>' % ''.join(g)

def chip(text, w):
    return ('<g><rect x="0" y="0" width="%d" height="46" rx="23" fill="#0B2B20"/><circle cx="24" cy="23" r="10" fill="#B5E655"/>'
            '<path d="M19 23 l4 4 l7 -8" fill="none" stroke="#0B2B20" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>' % w + t(44, 29, text, 15, 600, '#fff') + '</g>')

def place(g, x, y, r=0, s=1):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)">%s</g>' % (x, y, r, s, g)

def familiar_svgs():
    bg_b = '<rect width="100%" height="100%" fill="#EFE9DC"/>'
    bg_a = '<rect width="100%" height="100%" fill="#E9F2EA"/>'
    land_b = (bg_b + place(chat_phone(), 60, 50, -2) + place(register(), 390, 80, -5) + place(note(['Court free Saturday', '6 pm? Call back']), 760, 60, 6)
              + place(envelope(), 400, 430, -3) + place(sheet(), 690, 330, 4) + place(shot(), 980, 300, -6) + place(consent(), 1000, 40, 5))
    land_a = (bg_a + place(calm_laptop(), 70, 60, 0, .95) + place(calm_phone(), 830, 50) + place(chip('Everyone told at once', 240), 90, 480) + place(chip('Fees up to date', 190), 350, 480)
              + place(chip('Consent in the app', 210), 90, 540) + place(chip('Attendance marked', 210), 320, 540))
    port_b = (bg_b + place(chat_phone(), 30, 30, -2, .92) + place(register(), 300, 60, 5, .84) + place(note(['Court free Saturday', '6 pm? Call back']), 330, 330, -5, .95)
              + place(sheet(), 40, 540, 3, .88) + place(envelope(), 330, 560, -4, .95))
    port_a = (bg_a + place(calm_phone(), 322, 36, 0, .95) + place(chip('Everyone told at once', 240), 330, 560, 0, .95) + place(chip('Fees up to date', 190), 330, 616, 0, .95) + place(chip('Attendance marked', 210), 330, 672, 0, .95))
    def svg(vb, inner, cls, aspect):
        return '<svg class="%s" viewBox="%s" preserveAspectRatio="%s" aria-hidden="true">%s</svg>' % (cls, vb, aspect, inner)
    return (svg('0 0 1200 620', land_b, 'fm-before fm-land', 'xMidYMid meet') + svg('0 0 1200 620', land_a, 'fm-after fm-land', 'xMidYMid meet'),
            svg('0 0 600 760', port_b, 'fm-before fm-port', 'xMidYMid slice') + svg('0 0 600 760', port_a, 'fm-after fm-port', 'xMidYMid slice'))

# ---------- home ----------
def hero_slide(i, img, origin):
    """One photo of the hero reel. Only the first loads with the page; the script loads the next one just before it is needed."""
    a, b = SIZES.get(img, (1280, 1920))
    d = 'data-' if i else ''
    return ('<picture class="hx-s%s" style="--o:%s"><source media="(max-width:640px)" %ssrcset="assets/photos/%s-port.webp">'
            '<img %ssrc="assets/photos/%s-%d.webp" %ssrcset="assets/photos/%s-%d.webp %dw, assets/photos/%s-%d.webp %dw" sizes="100vw" alt=""%s></picture>'
            % (' on' if i == 0 else '', origin, d, img, d, img, a, d, img, a, a, img, b, b, ' fetchpriority="high"' if i == 0 else ' decoding="async"'))

def hero():
    R = C.HERO['reel']
    cards = ''.join('<li class="lc%s"><span class="pc">%s<span><em>%s</em><b>%s</b><small>%s</small></span></span></li>'
                    % (' lc-ai' if em == 'AI Assistant' else '', ico(ic), em, b, sm) for _, _, _, ic, em, b, sm in R)
    slides = ''.join(hero_slide(i, img, o) for i, (_, img, o, *_r) in enumerate(R))
    rail = ''.join('<li><button type="button"%s aria-label="Show %s"><i></i><span>%s</span></button></li>'
                   % (' aria-current="true"' if i == 0 else '', sp.lower(), sp) for i, (sp, *_r) in enumerate(R))
    return '''<section class="hx" data-over data-reel aria-labelledby="hxH">
  <div class="hx-ph" aria-hidden="true">%s</div>
  <div class="hx-sh" aria-hidden="true"></div>
  <div class="wrap hx-g">
    <div class="hx-t">
      <p class="eb">%s</p>
      <h1 id="hxH">%s</h1>
      <p class="lead">%s</p>
      <div class="btns"><a class="btn pu" href="#contact">Book a demo</a><a class="btn glass" href="https://wa.me/%s" target="_blank" rel="noopener">%sChat on WhatsApp</a></div>
      <a class="go hx-go" href="#ai">See what you can ask it</a>
    </div>
    <ul class="lcs" data-cards aria-hidden="true">%s</ul>
  </div>
  <div class="wrap hx-rl" role="group" aria-label="Sports in the background">
    <button class="hx-pp" type="button" aria-label="Pause the sports"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="p1" d="M9 6v12M15 6v12"/><path class="p2" d="M8 5.5v13l10.5-6.5z"/></svg></button>
    <ol>%s</ol>
    <p class="hx-now" aria-hidden="true">%s</p>
  </div>
</section>
''' % (slides, C.HERO['eb'], C.HERO['h1'], C.HERO['lead'], C.WA, wa_icon(), cards, rail, R[0][0])

def sports():
    s = C.SPORTS
    tiles = ''.join('<li class="sp rv" style="--i:%d">%s<div class="sp-t"><h3>%s</h3><p>%s</p></div></li>'
                    % (i % 4, photo(img, sizes='(max-width:560px) 50vw, 25vw'), name, line) for i, (name, img, line) in enumerate(s['tiles']))
    return '''<section class="sec" id="sports" aria-labelledby="spH">
  <div class="wrap">
    %s
    <ul class="sp-g">%s</ul>
    <p class="sp-more">%s</p>
  </div>
</section>
''' % (head_block(s['eb'], s['h2'], s['lead']).replace('class="h2"', 'class="h2" id="spH"'), tiles, s['more'])

def ai_section(sid='ai'):
    a = C.AI
    job = lambda ic, n, txt: '<li>%s<span><b>%s</b><q>%s</q></span></li>' % (ico(ic), n, txt)
    who = ''.join('<li>%s<span><b>%s</b> \u00b7 <span>%s</span></span></li>' % (ico('users' if 'Owners' in n else 'whistle'), n, w) for n, w in a['who'])
    chat = ''.join('<li class="%s"><small>%s%s</small><span>%s</span></li>' % ('me' if w == 'you' else 'bot', 'You' if w == 'you' else 'AI Assistant', '<em>Asks first</em>' if ask else '', txt) for w, txt, ask in a['chat'])
    pts = ''.join('<li>%s<b>%s</b><span>%s</span></li>' % (ico(ic), n, txt) for ic, n, txt in a['points'])
    return '''<section class="sec ai" id="%s" aria-labelledby="%sH">
  <div class="wrap">
    %s
    <ul class="ai-who" aria-label="Who uses it">%s</ul>
    <div class="ai-g2"><div><h3 class="ai-jh">Ask it to do the work</h3><ul class="ai-j">%s</ul><h3 class="ai-jh">Ask it for the answer</h3><ul class="ai-j">%s</ul></div>
    <div class="ai-c"><p>For example</p><ul>%s</ul></div></div>
    <ul class="ai-p">%s</ul>
  </div>
</section>
''' % (sid, sid, head_block(a['eb'], a['h2'], a['lead'], extra='<p class="ai-hl">%s</p>' % a['hl']).replace('class="h2"', 'class="h2" id="%sH"' % sid),
       who, ''.join(job(*x) for x in a['do']), ''.join(job(*x) for x in a['report']), chat, pts)

def familiar():
    f = C.FAMILIAR
    land, port = familiar_svgs()
    pairs = ''.join('<li class="rv" style="--i:%d"><s>%s</s><b>%s</b></li>' % (i, a, b) for i, (a, b) in enumerate(f['pairs']))
    return '''<section class="sec" id="familiar" aria-labelledby="fmH">
  <div class="wrap">
    %s
    <div class="fm-box" data-fm>
      %s%s
      <span class="fm-tag b">The usual way</span><span class="fm-tag a">With Athleo</span>
      <span class="fm-line" aria-hidden="true"></span>
      <input class="fm-range" type="range" min="0" max="100" value="50" aria-label="Drag to compare the usual way with Athleo">
      <span class="fm-knob" aria-hidden="true"></span>
    </div>
    <ul class="fm-l">%s</ul>
  </div>
</section>
''' % (head_block(f['eb'], f['h2'], f['lead']).replace('class="h2"', 'class="h2" id="fmH"'), land, port, pairs)

def month():
    m = C.MONTH
    btns = ''.join('<li><button type="button">%s<small>%s</small><b>%s</b></button></li>' % (ico(ic), who, ttl) for who, ic, ttl, _ in m['steps'])
    track = '<span></span>' + '<i></i><span></span>' * (len(m['steps']) - 1)
    data = json.dumps([[w, ic, ttl, d] for w, ic, ttl, d in m['steps']], ensure_ascii=False).replace('</', '<\\/')
    return '''<section class="sec mo" id="month" aria-labelledby="moH" data-month>
  <div class="wrap">
    %s
    <div class="mo-g">
      <ol class="mo-l" aria-label="Moments in the month">%s</ol>
      <div class="mo-st" aria-live="polite"><button class="mo-pp" type="button"></button><div class="mo-track" aria-hidden="true">%s</div><div class="mo-card"></div></div>
    </div>
    <script type="application/json" class="mo-data">%s</script>
  </div>
</section>
''' % (head_block(m['eb'], m['h2'], m['lead']).replace('class="h2"', 'class="h2" id="moH"'), btns, track, data)

def benefits():
    b = C.BENEFITS
    cards = ''.join('<li class="rv" style="--i:%d"><article class="bn">%s<h3>%s</h3><p>%s</p><p class="bn-i">%s</p></article></li>'
                    % (i % 3, ico(ic), h, p, ''.join('<span>%s</span>' % x for x in inc)) for i, (ic, h, p, inc) in enumerate(b['cards']))
    return '''<section class="sec" id="benefits" aria-labelledby="bnH">
  <div class="wrap">
    %s
    <ul class="bn-g">%s</ul>
    <p class="bn-more"><a class="go" href="#features">See every feature in detail</a></p>
  </div>
</section>
''' % (head_block(b['eb'], b['h2'], b['lead']).replace('class="h2"', 'class="h2" id="bnH"'), cards)

def roles():
    r = C.ROLES
    cards = ''.join('<li class="rv" style="--i:%d">%s<h3>%s</h3><p>%s</p></li>' % (i, ico(ic), n, p) for i, (ic, n, p) in enumerate(r['cards']))
    return '''<section class="sec rl" id="roles" aria-labelledby="rlH">
  <div class="wrap">
    %s
    <ul class="rl-g">%s</ul>
  </div>
</section>
''' % (head_block(r['eb'], r['h2'], r['lead']).replace('class="h2"', 'class="h2" id="rlH"'), cards)

def apps():
    a = C.APPS
    cards = ''.join('<li class="rv" style="--i:%d">%s<small>%s</small><h3>%s</h3><p>%s</p></li>' % (i, ico(ic), plat, n, p) for i, (ic, n, plat, p) in enumerate(a['cards']))
    trust = ''.join('<li>%s%s</li>' % (ico(ic), n) for ic, n in a['trust'])
    return '''<section class="sec" id="apps" aria-labelledby="apH">
  <div class="wrap">
    %s
    <ul class="ap-g">%s</ul>
    <ul class="ap-tr">%s</ul>
    <p class="ap-dl">The apps are on the App Store and Google Play. <a class="go" href="%s" target="_blank" rel="noopener">Athleo on Google Play</a></p>
  </div>
</section>
''' % (head_block(a['eb'], a['h2'], a['lead']).replace('class="h2"', 'class="h2" id="apH"'), cards, trust, C.PLAY)

def steps():
    s = C.STEPS
    li = ''.join('<li class="rv" style="--i:%d"><b>%s</b><span>%s</span></li>' % (i, n, p) for i, (n, p) in enumerate(s['steps']))
    return '''<section class="sec st" aria-labelledby="stH">
  <div class="wrap">
    <p class="eb">%s</p><h2 class="h2" id="stH" style="margin-top:14px">%s</h2>
    <ul class="st-l">%s</ul>
  </div>
</section>
''' % (s['eb'], s['h2'], li)

def faq(items, sid='faq'):
    li = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in items)
    return '''<section class="sec" id="%s" aria-labelledby="%sH">
  <div class="wrap fq-g">
    <div><p class="eb">Questions</p><h2 class="h2" id="%sH">What academy owners <em>ask us</em></h2><p class="lead">Anything else, ask our Dubai team on WhatsApp. A person replies.</p>
    <a class="btn ghost" href="https://wa.me/%s" target="_blank" rel="noopener">%s%s</a></div>
    <div class="fq-l">%s</div>
  </div>
</section>
''' % (sid, sid, sid, C.WA, wa_icon(), C.WA_SHOW, li)

def cta(img='pitch-line'):
    return '''<section class="cta" aria-labelledby="ctaH%s">
  %s
  <div class="wrap"><h2 class="h2" id="ctaH%s">%s</h2><p>%s</p>
  <div class="btns"><a class="btn pu" href="#contact">Book a demo</a><a class="btn glass" href="https://wa.me/%s" target="_blank" rel="noopener">%sChat on WhatsApp</a></div></div>
</section>
''' % (img, photo(img), img, C.CTA['h2'], C.CTA['p'], C.WA, wa_icon())

def home():
    return hero() + sports() + ai_section() + familiar() + month() + benefits() + roles() + apps() + steps() + faq(C.FAQ) + cta()

# ---------- features ----------
def lc(x):
    """Lower case the first letter after a colon, unless the word is a name or short form (VAT, AED)."""
    return x[0].lower() + x[1:] if len(x) > 1 and x[1].islower() else x

def features():
    h = C.FEATURES_HERO
    tabs = ''.join('<a href="#f-%s">%s%s</a>' % (a['id'], ico(a['icon'], 'i'), a['tab']) for a in C.AREAS)
    out = '''<section class="ph" data-over aria-labelledby="ftH">
  %s
  <div class="wrap"><p class="eb">%s</p><h1 id="ftH">%s</h1><p class="lead">%s</p><nav class="tabs" aria-label="Parts of Athleo">%s<a href="#ai">%sAI Assistant</a></nav></div>
</section>
''' % (photo('football-aerial', lazy=False), h['eb'], h['h1'], h['lead'], tabs, ico('spark', 'i'))
    for k, a in enumerate(C.AREAS):
        pts = ''.join('<li>%s<span>%s</span></li>' % (ico(ic), t) for ic, t in a['pts'])
        seo = ''.join('<p>%s</p>' % x for x in a.get('seo', []))
        flow = ''
        if a['flow']:
            flow = '<div><h3>How it goes</h3><ol>%s</ol></div>' % ''.join('<li><b>%s:</b> %s</li>' % (b, lc(sub)) for b, sub in a['flow'])
        inc = '<div><h3>What it includes</h3><ul>%s</ul></div>' % ''.join('<li><b>%s:</b> %s</li>' % (b, lc(sub)) for b, sub in a['inc'])
        more = 'Everything in ' + a['eb'][0].lower() + a['eb'][1:]
        out += '''<section class="sec ar%s" id="f-%s" aria-labelledby="f-%sH">
  <div class="wrap">
    <div class="fx">
      <figure class="fa rv">%s</figure>
      <div class="fx-t">
        <p class="eb">%s</p>
        <h2 class="h2" id="f-%sH">%s</h2>
        <p class="lead">%s</p>
        <ul class="fx-pts">%s</ul>
      </div>
    </div>
    <details class="ar-more"><summary>%s</summary><div class="ar-body">%s<div class="ar-cols">%s%s</div></div></details>
  </div>
</section>
''' % (' flip' if k % 2 else '', a['id'], a['id'], FA.ART[a['id']](a['flow']), a['eb'], a['id'], a['h2'], a['lead'], pts, more, seo, flow, inc)
    S = C.FEATURES_SEO
    if S['paras']:
        out += '''<section class="sec ar-seo" aria-labelledby="fsH"><div class="wrap"><h2 class="h3" id="fsH">%s</h2>%s</div></section>
''' % (S['h2'] or 'Sports academy software in the UAE', ''.join('<p>%s</p>' % x for x in S['paras']))
    return out + cta('hockey-goal')

# ---------- book a demo ----------
def contact():
    c = C.CONTACT
    nxt = ''.join('<li><b>%s</b><span>%s</span></li>' % (b, s) for b, s in c['next'])
    opts = lambda xs: ''.join('<option>%s</option>' % x for x in xs)
    locs = ['Dubai', 'Abu Dhabi', 'Sharjah', 'Ajman', 'Ras Al Khaimah', 'Fujairah', 'Umm Al Quwain', 'Outside the UAE']
    ccs = ['+971', '+966', '+974', '+968', '+973', '+965', '+44', '+92', '+91']
    form = '''<div class="dfw" data-dfw>
<form class="df" novalidate>
  <div class="grid2">
    <div class="field full"><label for="d-co">Academy name</label><input id="d-co" name="company" autocomplete="organization" required><p class="err-t">Please enter your academy's name.</p></div>
    <div class="field"><label for="d-name">Your name</label><input id="d-name" name="name" autocomplete="name" required><p class="err-t">Please enter your name.</p></div>
    <div class="field"><label for="d-email">Email</label><input id="d-email" name="email" type="email" autocomplete="email" required><p class="err-t">Please enter a valid email address.</p></div>
    <div class="field full"><label for="d-phone">Phone or WhatsApp</label><div class="phone"><select name="country_code" aria-label="Country code">%s<option value="other">Other</option></select><input id="d-phone" name="phone" type="tel" autocomplete="tel-national" required></div><p class="err-t">Please enter a phone number.</p></div>
    <div class="field"><label for="d-sport">Sport <span class="opt">(optional)</span></label><select id="d-sport" name="module"><option value="">Choose</option>%s</select></div>
    <div class="field"><label for="d-size">Players <span class="opt">(optional)</span></label><select id="d-size" name="team_size"><option value="">Choose</option>%s</select></div>
    <div class="field full"><label for="d-loc">Location <span class="opt">(optional)</span></label><select id="d-loc" name="location"><option value="">Choose</option>%s</select></div>
    <div class="field full"><label for="d-msg">What would you like to improve? <span class="opt">(optional)</span></label><textarea id="d-msg" name="message" rows="3" placeholder="For example: chasing monthly fees, or telling families when sessions move"></textarea></div>
  </div>
  <div class="hp-f" aria-hidden="true"><label for="d-web">Website</label><input id="d-web" name="website" tabindex="-1" autocomplete="off"></div>
  <button class="btn pu df-go" type="submit">Book my demo</button>
  <p class="df-fine">We only use these details to arrange your demo. <a href="%s">Privacy policy</a></p>
</form>
<div class="df-state ok" tabindex="-1">
  <span class="ok-mk" aria-hidden="true"></span>
  <h3>Thank you</h3>
  <p>Our Dubai team will be in touch to agree a time for your demo.</p>
  <p class="pv-note" hidden>Preview only: nothing was sent from this preview.</p>
  <div class="btns"><a class="btn ghost" data-wa href="https://wa.me/%s" target="_blank" rel="noopener">%sMessage us on WhatsApp</a><button class="btn ghost" type="button" data-again>Send another</button></div>
</div>
<div class="df-state bad" tabindex="-1">
  <h3>We could not send your request</h3>
  <p>Your details are still in the form. Please send them on WhatsApp or email %s.</p>
  <div class="btns"><a class="btn ghost" data-wa href="https://wa.me/%s" target="_blank" rel="noopener">%sSend on WhatsApp</a><button class="btn pu" type="button" data-retry>Try again</button></div>
</div>
</div>''' % (opts(ccs), opts(c['sports']), opts(c['sizes']), opts(locs), C.PRIVACY, C.WA, wa_icon(), C.EMAIL, C.WA, wa_icon())
    return '''<section class="ph" data-over aria-labelledby="ctH">
  %s
  <div class="wrap"><p class="eb">%s</p><h1 id="ctH">%s</h1><p class="lead">%s</p></div>
</section>
<section class="sec" id="demo" aria-label="Book a demo">
  <div class="wrap ct-g">
    <div>
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">What happens next</h2>
      <ol class="ct-next">%s</ol>
      <div class="pr" id="pricing"><h2>%s</h2><p>%s</p></div>
      <ul class="ct-c">
        <li><a href="https://wa.me/%s" target="_blank" rel="noopener"><span class="ico" aria-hidden="true">%s</span>WhatsApp %s</a></li>
        <li><a href="mailto:%s">%s%s</a></li>
        <li><span>%sOptimaVentures, Dubai Silicon Oasis, Dubai, UAE</span></li>
      </ul>
    </div>
    <div class="fcard"><h2>Book your demo</h2><p>It takes a minute. A person from our Dubai team replies.</p>%s</div>
  </div>
</section>
''' % (photo('badminton-court', lazy=False, pos='50% 40%'), c['eb'], c['h1'], c['lead'], nxt, c['pricing_h'], c['pricing_p'], C.WA, wa_icon(), C.WA_SHOW, C.EMAIL, ico('mail'), C.EMAIL, ico('pin'), form)

# ---------- page frame ----------
NAV = [('#features', 'Features'), ('#ai', 'AI Assistant'), ('#sports', 'Sports'), ('#apps', 'Apps'), ('#pricing', 'Pricing')]
def header():
    nav = ''.join('<a href="%s">%s</a>' % h for h in NAV)
    return '''<a class="skip" href="#main">Skip to content</a>
<header class="hdr" id="hdr">
  <div class="wrap hd">
    <a class="logo" href="#home" aria-label="Athleo home"><img src="assets/athleo-mark.png" alt="" width="96" height="95">Athleo</a>
    <nav class="nav" aria-label="Main">%s</nav>
    <a class="btn pu sm" href="#contact">Book a demo</a>
    <button class="menu" id="menuBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
  </div>
  <nav class="mnav" id="mnav" aria-label="Mobile"><a href="#home">Home</a>%s<a class="btn pu" href="#contact">Book a demo</a><a class="btn ghost" href="https://wa.me/%s" target="_blank" rel="noopener">%sChat on WhatsApp</a></nav>
</header>
''' % (nav, nav, C.WA, wa_icon())

def footer():
    return '''<footer class="ft">
  <div class="wrap">
    <div class="ft-g">
      <div><a class="logo" href="#home"><img src="assets/athleo-mark.png" alt="" width="96" height="95">Athleo</a><p>Sports academy software from OptimaVentures, made in Dubai Silicon Oasis for academies in the UAE.</p></div>
      <div><h3>Athleo</h3><ul><li><a href="#features">Features</a></li><li><a href="#ai">AI Assistant</a></li><li><a href="#sports">Sports</a></li><li><a href="#apps">Apps</a></li></ul></div>
      <div><h3>Get started</h3><ul><li><a href="#contact">Book a demo</a></li><li><a href="#pricing">Pricing</a></li><li><a href="#faq">Questions</a></li><li><a href="%s" target="_blank" rel="noopener">Google Play</a></li></ul></div>
      <div><h3>Contact</h3><ul><li><a href="https://wa.me/%s" target="_blank" rel="noopener">WhatsApp %s</a></li><li><a href="mailto:%s">%s</a></li><li><a href="%s" target="_blank" rel="noopener">OptimaVentures</a></li></ul></div>
    </div>
    <div class="ft-b"><span>\u00a9 2026 OptimaVentures Consultancy FZCO</span><nav aria-label="Legal"><a href="%s">Privacy Policy</a><a href="%s">Terms and Conditions</a><a href="#delete-account">Delete your account</a><button type="button" id="toTop">Back to top</button></nav></div>
  </div>
</footer>
<a class="waf" href="https://wa.me/%s" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">%s</a>
''' % (C.PLAY, C.WA, C.WA_SHOW, C.EMAIL, C.EMAIL, COMPANY, C.PRIVACY, C.TERMS, C.WA, wa_icon())

VIEWS = {'home': home(), 'features': features(), 'contact': contact(),
         'privacy-policy': LG.render(LG.athleo_privacy()), 'terms': LG.render(LG.athleo_terms()), 'delete-account': LG.render(LG.athleo_delete())}

# ---------- checks on the words ----------
def prose(s):
    s = re.sub(r'<(style|script)[^>]*>.*?</\1>', '', s, flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', ' ', s))
allp = prose(''.join(VIEWS.values()) + header() + footer())
for bad in ['\u2014', '\u2013', ' - ']:
    if bad in allp: print('check connector:', repr(bad), allp[allp.index(bad) - 60: allp.index(bad) + 60])
for word in ['Arabic', 'partner', 'seamless', 'cutting-edge', 'leverage', 'empower', 'robust', 'revolution', 'streamline', 'game changer', 'world-class', 'screenshot of']:
    for m in re.finditer(re.escape(word), allp, re.I):
        print('check word:', word, '|', allp[max(0, m.start() - 50): m.end() + 50].replace('\n', ' '))

css = open('css/athleo.css').read() + ':root{--lg-a:var(--blue);--lg-t:#fff}\n' + LG.CSS
META = {k: {'t': p['t'], 'd': p['d']} for k, p in C.PAGES.items()}
js = open('js/athleo.js').read().replace('{{META}}', json.dumps(META, ensure_ascii=False))
sprite = open('sprite.svg').read()

def head(k, root, extra=''):
    p = C.PAGES[k]
    return '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#0B1630">
<link rel="icon" href="%sassets/favicon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="%sassets/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="%sassets/apple-touch-icon.png">
<link rel="preload" href="%sassets/fonts/outfit-var.woff2" as="font" type="font/woff2" crossorigin>
%s</head>
''' % (E(p['t']), E(p['d']), root, root, root, root, extra)

# ---------- 1. the one file preview ----------
spa_views = ''.join('<div class="view" data-view="%s"%s>\n%s</div>\n' % (k, '' if k == 'home' else ' hidden', v) for k, v in VIEWS.items())
preview = (head('home', '', '<style>\n%s\n</style>\n' % css)
           + '<body>\n' + sprite + '\n' + header() + '<main id="main">\n' + spa_views + '</main>\n' + footer()
           + '<script>\n%s</script>\n</body>\n</html>\n' % js.replace('{{LEAD_URL}}', ''))
os.makedirs('../preview', exist_ok=True)
open('../preview/index.html', 'w').write(preview)
print('preview:', len(preview) // 1024, 'KB')

# ---------- 2. the launch folder ----------
OUT = '../dist'
if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/assets')
dcss = css.replace('url(assets/', 'url(')
djs = js.replace('{{LEAD_URL}}', LEAD_URL)
open(OUT + '/assets/site.css', 'w').write(dcss)
open(OUT + '/assets/site.js', 'w').write(djs)
VER = {k: hashlib.sha1(v.encode()).hexdigest()[:10] for k, v in (('css', dcss), ('js', djs))}
id_page = {}
for k, v in VIEWS.items():
    for m in re.finditer(r'\sid="([^"]+)"', v): id_page.setdefault(m.group(1), k)

def page_url(k): return DOMAIN + '/' + C.PAGES[k]['path']
def text(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()
ORG = {'@type': 'Organization', '@id': COMPANY + '/#org', 'name': 'OptimaVentures', 'legalName': 'OptimaVentures Consultancy FZCO', 'url': COMPANY + '/',
       'email': C.EMAIL, 'telephone': '+' + C.WA, 'address': {'@type': 'PostalAddress', 'streetAddress': 'Dubai Silicon Oasis', 'addressLocality': 'Dubai', 'addressCountry': 'AE'}}
APP = {'@type': 'SoftwareApplication', '@id': DOMAIN + '/#app', 'name': 'Athleo', 'applicationCategory': 'BusinessApplication', 'applicationSubCategory': 'Sports academy management',
       'operatingSystem': 'Web, iOS, Android', 'url': DOMAIN + '/', 'provider': {'@id': COMPANY + '/#org'}, 'image': DOMAIN + '/assets/og/home.jpg',
       'description': 'Sports academy software for the UAE: enrollment, fees, schedules, attendance, player progress, tournaments and court booking, with an AI Assistant.',
       'featureList': ['Enrollment with one branded link', 'Monthly fees, reminders, card payments and transfer slips', 'Session calendar and broadcasts', 'Attendance marked by coaches',
                       'Development reviews, stats, appreciations and MVP awards', 'Tournaments with consent and fees in the app', 'Court booking with card payment', 'Promotions',
                       'Branches, roles and white label', 'AI Assistant for owners, managers and coaches']}
def ld(k, body):
    g = [ORG, {'@type': 'WebSite', '@id': DOMAIN + '/#website', 'url': DOMAIN + '/', 'name': 'Athleo', 'publisher': {'@id': COMPANY + '/#org'}, 'inLanguage': 'en'}, APP]
    crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': DOMAIN + '/'}]
    if k != 'home': crumbs.append({'@type': 'ListItem', 'position': 2, 'name': C.PAGES[k]['name'], 'item': page_url(k)})
    g.append({'@type': 'WebPage', '@id': page_url(k) + '#page', 'url': page_url(k), 'name': C.PAGES[k]['t'], 'description': C.PAGES[k]['d'], 'isPartOf': {'@id': DOMAIN + '/#website'},
              'about': {'@id': DOMAIN + '/#app'}, 'inLanguage': 'en', 'breadcrumb': {'@type': 'BreadcrumbList', 'itemListElement': crumbs}})
    qa = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', body, re.S)
    if qa: g.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': text(q), 'acceptedAnswer': {'@type': 'Answer', 'text': text(a)}} for q, a in qa]})
    return '<script type="application/ld+json">%s</script>\n' % json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

def links(s, k, root):
    def href(m):
        x = m.group(1)
        if x == 'home': return 'href="%s"' % (root or './')
        if x in C.PAGES: return 'href="%s%s"' % (root, C.PAGES[x]['path'])
        w = id_page.get(x)
        if w and w != k: return 'href="%s%s#%s"' % (root, C.PAGES[w]['path'], x)
        return m.group(0)
    s = re.sub(r'href="#([^"]+)"', href, s)
    return s.replace('src="assets/', 'src="%sassets/' % root).replace('srcset="assets/', 'srcset="%sassets/' % root).replace(', assets/', ', %sassets/' % root).replace('href="assets/', 'href="%sassets/' % root)

written = []
for k, p in C.PAGES.items():
    root = '' if k == 'home' else '../'
    url = page_url(k)
    extra = ('<link rel="canonical" href="%s">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="Athleo">\n<meta property="og:locale" content="en_AE">\n'
             '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n<meta property="og:url" content="%s">\n'
             '<meta property="og:image" content="%s/assets/og/%s.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
             '<meta name="twitter:card" content="summary_large_image">\n<link rel="stylesheet" href="%sassets/site.css?v=%s">\n%s'
             % (url, E(p['t']), E(p['d']), url, DOMAIN, p.get('og', k), root, VER['css'], ld(k, VIEWS[k])))
    doc = (head(k, root, extra) + '<body data-page="%s">\n' % k + sprite + '\n' + header() + '<main id="main">\n<div class="view" data-view="%s">\n%s</div>\n</main>\n' % (k, VIEWS[k])
           + footer() + '<script src="%sassets/site.js?v=%s"></script>\n</body>\n</html>\n' % (root, VER['js']))
    doc = re.sub(r'(<a )(href="#%s">)' % re.escape(k), r'\1aria-current="page" \2', doc)
    doc = links(doc, k, root)
    d = OUT + '/' + p['path']; os.makedirs(d, exist_ok=True)
    open(d + 'index.html', 'w').write(doc); written.append(d + 'index.html')

NF = LG.render(LG.not_found([('Home', '#home'), ('Features', '#features'), ('Book a demo', '#contact'), ('Questions', '#faq'), ('Privacy Policy', '#privacy-policy'), ('Terms and Conditions', '#terms')]))
C.PAGES['404'] = dict(path='', name='Page not found', t='Page not found | Athleo', d='This page is not here. Find your way back to Athleo, the sports academy software for the UAE.')
doc = (head('404', '/', '<meta name="robots" content="noindex">\n<link rel="stylesheet" href="/assets/site.css?v=%s">\n' % VER['css']) + '<body data-page="404">\n' + sprite + '\n' + header()
       + '<main id="main">\n<div class="view" data-view="404">\n%s</div>\n</main>\n' % NF + footer() + '<script src="/assets/site.js?v=%s"></script>\n</body>\n</html>\n' % VER['js'])
open(OUT + '/404.html', 'w').write(links(doc, '404', '/')); del C.PAGES['404']
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    '  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % (page_url(k), TODAY) for k in C.PAGES) + '</urlset>\n'
open(OUT + '/sitemap.xml', 'w').write(sm)
open(OUT + '/robots.txt', 'w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % DOMAIN)

used = set()
for f in written + [OUT + '/assets/site.css']:
    s = open(f).read()
    used |= set(re.findall(r'assets/([A-Za-z0-9_./-]+\.(?:png|jpg|webp|svg|woff2?))', s))
    used |= set('fonts/' + x for x in re.findall(r'url\(fonts/([^)]+)\)', s))
for u in sorted(used):
    if os.path.exists('assets/' + u):
        os.makedirs(os.path.dirname(OUT + '/assets/' + u), exist_ok=True); shutil.copy('assets/' + u, OUT + '/assets/' + u)
    elif not u.startswith('og/'): print('missing asset:', u)
for f in os.listdir('assets/og') if os.path.isdir('assets/og') else []:
    os.makedirs(OUT + '/assets/og', exist_ok=True); shutil.copy('assets/og/' + f, OUT + '/assets/og/' + f)
print('launch:', len(written), 'pages,', len(used), 'assets')
# the preview gets the same assets beside it, so the one file can be published as it is
if os.path.isdir('../preview/assets'): shutil.rmtree('../preview/assets')
for u in sorted(used | set(re.findall(r'assets/([A-Za-z0-9_./-]+\.(?:png|jpg|webp|svg|woff2?))', preview))):
    if os.path.exists('assets/' + u):
        os.makedirs(os.path.dirname('../preview/assets/' + u), exist_ok=True); shutil.copy('assets/' + u, '../preview/assets/' + u)
