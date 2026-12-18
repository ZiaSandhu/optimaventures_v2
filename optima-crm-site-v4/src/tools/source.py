"""Reads the approved Optima CRM content from the company site (src/parts/30_crm.html),
so the product site uses the same words and screens and never drifts from them."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
CO = os.path.normpath(os.path.join(HERE, '..', '..', '..', 'src', 'parts'))
CRM = open(os.path.join(CO, '30_crm.html')).read()
HOME = open(os.path.join(CO, '10_home.html')).read()


def block(s, start, tag=None):
    """The element that starts at index `start`, up to and including its matching closing tag."""
    tag = tag or re.match(r'<([a-z0-9]+)', s[start:]).group(1)
    depth, i = 0, start
    pat = re.compile(r'<(/?)%s\b[^>]*>' % tag)
    for m in pat.finditer(s, start):
        if m.group(1): depth -= 1
        elif not m.group(0).endswith('/>'): depth += 1
        if depth == 0: return s[start:m.end()]
    raise ValueError('unclosed ' + tag)


def find(s, opening):
    i = s.index(opening)
    return block(s, i)


def inner_text(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h)).strip()


CRM_CSS = re.search(r'<style>(.*?)</style>', CRM, re.S).group(1)


def css_rules(css, pattern):
    """Rules whose selector matches `pattern`, kept inside their @media wrapper."""
    out, i = [], 0
    for m in re.finditer(r'(@media[^{]+)\{((?:[^{}]*\{[^{}]*\})*)\s*\}|([^{}@]+)\{([^{}]*)\}', css):
        if m.group(1):
            inner = [r for r in re.findall(r'[^{}]+\{[^{}]*\}', m.group(2)) if re.search(pattern, r.split('{')[0])]
            if inner: out.append(m.group(1) + '{' + ''.join(x.strip() for x in inner) + '}')
        elif re.search(pattern, m.group(3)):
            out.append(m.group(3).strip() + '{' + m.group(4) + '}')
    return '\n'.join(out)


HOME_CSS = ''.join(re.findall(r'<style>(.*?)</style>', HOME, re.S))


def part(pid):
    """One part of Optima CRM, as the approved pieces of its article on the company page."""
    a = find(CRM, '<article class="prt" id="%s"' % pid)
    d = {
        'aud': inner_text(re.search(r'<p class="prt-k"><b>(.*?)</b>', a).group(1)),
        'name': inner_text(re.search(r'<p class="prt-k"><b>.*?</b><span>(.*?)</span>', a).group(1)),
        'h': inner_text(re.search(r'<h3 class="ft-h"[^>]*>(.*?)</h3>', a).group(1)),
        'p': inner_text(re.search(r'<p class="prt-p">(.*?)</p>', a).group(1)),
        'fl': find(a, '<div class="fl" data-fl>'),
        'fig': find(a, '<div class="ft-fig">'),
        'inc': find(a, '<div class="ft-inc">'),
    }
    d['fl_title'] = inner_text(re.search(r'<h4 class="ft-sub">(.*?)</h4>', d['fl']).group(1))
    d['fl'] = re.sub(r'<h4 class="ft-sub">.*?</h4>', '', d['fl'], count=1)
    d['inc'] = re.sub(r'<h4 class="ft-sub">.*?</h4>', '', d['inc'], count=1)
    d['tiles'] = re.findall(r'<li tabindex="0">.*?</li>', d['inc'])
    d['img'] = re.search(r'<img src="assets/([^"]+)"', d['fig']).group(1)
    return d


PARTS = {k: part(k) for k in ['lead-management', 'brokerage-platform', 'property-management', 'developer-platform']}

SEC = {
    'hero': find(CRM, '<section class="bh" data-bh>'),
    'cmp': find(CRM, '<section class="sec" aria-labelledby="crmPb">'),
    'apps': find(CRM, '<section class="sec apps" aria-labelledby="crmApps">'),
    'ax': find(CRM, '<section class="sec ax" aria-labelledby="crmAx">'),
    'clients': find(CRM, '<section class="sec crm-clients" aria-labelledby="crmClients">'),
    'su': find(CRM, '<section class="sec su" aria-labelledby="crmSu">'),
}
APP = {k: find(CRM, '<article class="app-c" id="%s"' % k) for k in ['app-agents', 'app-owners', 'app-tenants']}
FAQ = re.findall(r'<details><summary>.*?</summary><p>.*?</p></details>', CRM, re.S)
FAQ_BY_Q = {inner_text(re.search(r'<summary>(.*?)</summary>', f).group(1)): f for f in FAQ}
CRM_BLOCK_HOME = find(HOME, '<div class="sol-fig">')
