"""Builds the detailed sections of the Optima CRM and Athleo pages and writes them into the page parts."""
import re, html

def esc(t): return html.escape(t, quote=False)

def pos(x, y, w=None, r=None, mx=None, my=None, mw=None, mr=None):
    v = [f'--x:{x}%', f'--y:{y}%']
    if w is not None: v.append(f'--w:{w}%')
    if r is not None: v.append(f'--r:{r}deg')
    if mx is not None: v.append(f'--mx:{mx}%')
    if my is not None: v.append(f'--my:{my}%')
    if mw is not None: v.append(f'--mw:{mw}%')
    if mr is not None: v.append(f'--mr:{mr}deg')
    return ';'.join(v)

ARROWS = '<svg viewBox="0 0 24 24"><path d="m8 7-5 5 5 5M16 7l5 5-5 5"/></svg>'

def cmp(product, before, after, pairs, note):
    sr = ''.join(f'<li>Before: {p}. With {product}: {f}.</li>' for p, f in pairs)
    return (f'    <div class="cmp" data-cmp data-slant>\n'
            f'      <div class="cmp-a" aria-hidden="true"><span class="cmp-tag">The usual way</span>{before}</div>\n'
            f'      <div class="cmp-b" aria-hidden="true"><span class="cmp-tag">With {product}</span>{after}</div>\n'
            f'      <div class="cmp-h"><span class="cmp-k" role="slider" tabindex="0" aria-label="Compare the usual way with {product}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50">{ARROWS}</span></div>\n'
            f'    </div>\n'
            f'    <p class="cmp-n"><span><b>Drag the slash</b> to compare.</span><span>{note}</span></p>\n'
            f'    <ul class="sr">{sr}</ul>')

def sheet(title, head, rows, style, cls=''):
    th = ''.join(f'<th>{h}</th>' for h in head)
    q = ' class="q"'
    tr = ''.join('<tr>' + ''.join('<td%s>%s</td>' % (q if c in ('?', 'No', 'Sold?') else '', c) for c in r) + '</tr>' for r in rows)
    return f'<div class="cx cx-card cx-sheet {cls}" style="{style}"><p class="cx-t">{title}</p><table><tr>{th}</tr>{tr}</table></div>'

def chat(msgs, style, cls=''):
    return f'<div class="cx cx-chat {cls}" style="{style}">' + ''.join(f'<p>{m}<small>{t}</small></p>' for m, t in msgs) + '</div>'

def note(text, style, cls=''):
    return f'<p class="cx cx-note {cls}" style="{style}">{text}</p>'

def scrap(text, style, cls=''):
    return f'<p class="cx cx-scrap {cls}" style="{style}">{text}</p>'

def chq(text, style, cls=''):
    return f'<div class="cx cx-chq {cls}" style="{style}"><i></i><i></i><b>{text}</b></div>'

def copies(items, style, cls=''):
    return f'<div class="cx cx-copy {cls}" style="{style}">' + ''.join(f'<span><b>{a}</b>{b}</span>' for a, b in items) + '</div>'

def chip(text, style, cls=''):
    return f'<p class="cmp-c {cls}" style="{style}">{text}</p>'

def img(src, w, h, style, cls=''):
    return f'<img class="cmp-img {cls}" src="assets/{src}" alt="" width="{w}" height="{h}" loading="lazy" style="{style}">'

CRM_BEFORE = ''.join([
    sheet('leads_final_v3.xlsx', ['Source', 'Agent', 'Called?'],
          [['Bayut', '?', 'No'], ['Property Finder', '?', '?'], ['Facebook ad', '?', 'No'], ['Dubizzle', '?', '?'], ['Website', '?', 'No']],
          pos(3, 12, 27, -2, 4, 11, 50, -3)),
    chat([('Who took this morning\'s Bayut lead?', '09:14'), ('Is 1204 still available?', '09:21'),
          ('Did the cheque for 3B clear?', '10:02'), ('Can someone post this on Property Finder too?', '10:40')],
         pos(32, 9, 24, 0, 3, 47, 50)),
    note('Renew the 2B lease before it runs out!', pos(6, 64, 16, -6, 6, 82, 40, -4)),
    chq('Post dated cheques', pos(25, 70, 17, 5), 'dt'),
    copies([('Bayut', 'Same listing, typed again'), ('Property Finder', 'Same listing, typed again'), ('Dubizzle', 'Same listing, typed again')],
           pos(60, 13, 21, 2), 'dt'),
    scrap('Commission split? Ask accounts', pos(62, 66, 17, -3), 'dt'),
    sheet('units_available_OLD.xlsx', ['Unit', 'Status'], [['1204', '?'], ['1206', 'Sold?'], ['1301', '?']], pos(84, 40, 13, 4), 'dt'),
])
CRM_AFTER = ''.join([
    img('show-crm-leads-hd.webp', 2000, 902, pos(12, 14, 72), 'dt'),
    img('crm-agent-phone-hd.webp', 739, 1600, pos(0, 0, 0, None, 58, 9, 36), 'mo'),
    chip('Every lead assigned the moment it arrives', pos(56, 7, None, None, 52, 66)),
    chip('Published to Bayut, Property Finder and Dubizzle', pos(58, 86, None, None, 52, 80)),
    chip('Bounced cheques flagged', pos(79, 30), 'dt'),
    chip('Reminder before a lease runs out', pos(74, 66), 'dt'),
    chip('Live availability for your brokers', pos(6, 8), 'dt'),
    chip('Commissions tracked to payment', pos(6, 86), 'dt'),
])
CRM_PAIRS = [('leads sit in a spreadsheet and nobody knows who called', 'every lead is assigned to an agent the moment it arrives'),
             ('listings are typed again into every portal', 'a listing is added once and published to Bayut, Property Finder and Dubizzle'),
             ('post dated cheques sit in a drawer', 'every cheque is recorded and bounced cheques are flagged'),
             ('renewals depend on someone remembering', 'a reminder arrives before a lease runs out'),
             ('unit availability lives in old spreadsheets', 'your sales team and your brokers share live availability'),
             ('commissions are worked out by hand', 'commissions are tracked to payment')]

ATH_BEFORE = ''.join([
    chat([('Is training on today?', '15:02'), ('Which court are we on?', '15:05'),
          ('Sorry, I will send the fee tomorrow', '15:20'), ('Was my son at training on Tuesday?', '16:41')],
         pos(4, 12, 25, 0, 3, 11, 52)),
    sheet('Attendance register', ['Player', 'Tue', 'Thu'], [['Player 1', '✓', '?'], ['Player 2', '?', '✓'], ['Player 3', '✓', 'No'], ['Player 4', '?', '?']],
          pos(31, 10, 21, 3, 4, 58, 46, -3)),
    note('Court free Saturday 6 pm? Call back', pos(8, 66, 16, -5, 6, 84, 40, -4)),
    chq('Tournament fees, cash', pos(31, 68, 17, -4), 'dt'),
    scrap('Bank transfer screenshot.jpg, which player?', pos(60, 14, 19, 3), 'dt'),
    scrap('Consent form: sign and return by Friday', pos(64, 64, 17, -2), 'dt'),
    sheet('fees_september.xlsx', ['Player', 'Paid?'], [['Player 1', '?'], ['Player 2', 'No'], ['Player 3', '?']], pos(84, 38, 13, -3), 'dt'),
])
ATH_AFTER = ''.join([
    img('ath-dash.webp', 1128, 564, pos(14, 14, 68), 'dt'),
    img('ath-p3.webp', 444, 900, pos(0, 0, 0, None, 58, 9, 36), 'mo'),
    chip('Fees paid by card or slip in the app', pos(56, 7, None, None, 52, 66)),
    chip('One message to every family', pos(60, 86, None, None, 52, 80)),
    chip('Attendance marked by coaches', pos(79, 30), 'dt'),
    chip('Courts booked and paid online', pos(74, 66), 'dt'),
    chip('Reminders to parents who owe', pos(6, 8), 'dt'),
    chip('Consent and payment in the app', pos(6, 86), 'dt'),
])
ATH_PAIRS = [('families ask in group chats if training is on', 'every session, venue and court is in the app'),
             ('fees are chased one parent at a time', 'fees are created every month and parents who owe get a reminder'),
             ('transfer screenshots arrive on different phones', 'parents pay by card or upload the slip, and you approve it'),
             ('attendance is kept on paper', 'coaches mark it on their phone and parents see it straight away'),
             ('tournament consent and fees come on paper and in cash', 'parents give consent and pay in the app'),
             ('court bookings come by phone', 'customers book and pay online')]

def flow(title, steps):
    li = ''.join(f'<li><span class="fl-i" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#{ic}"/></svg></span><b>{b}</b><small>{sm}</small></li>' for ic, b, sm in steps)
    return (f'        <div class="fl" data-fl><h4 class="ft-sub">{title}</h4>'
            f'<div class="fl-w"><ol class="fl-r" style="--n:{len(steps)}">{li}</ol></div></div>')

INC_IC = {'Portal leads': 'ni-lead', 'Facebook and Instagram lead ads': 'ni-target', 'WhatsApp and website forms': 'ni-web', 'Automatic assignment': 'ni-route', 'Follow up reminders': 'ni-bell', 'Contact rate by agent': 'ni-chart', 'Account pipeline': 'ni-funnel', 'Why leads were lost': 'ni-alert', 'WhatsApp inbox': 'ni-inbox', 'Campaigns': 'ni-send', 'Tasks and meetings': 'ni-cal', 'Action centre': 'ni-eye', 'One listing hub': 'ni-list', 'Portal publishing': 'ni-web', 'Status on every portal': 'ni-check', 'Leads by portal': 'ni-lead', 'Deal pipeline': 'ni-funnel', 'Digital sales offers': 'ni-doc', 'Finance': 'ni-coin', 'Commission tracking': 'ni-paid', 'Agent activity': 'ni-users', 'Listings on mobile': 'ni-phone', 'Calendar and tasks': 'ni-cal', 'Tenancy contracts': 'ni-doc', 'Lease quotations': 'ni-lease', 'Management agreements': 'ni-key', 'Approvals': 'ni-check', 'Ejari': 'ni-reg', 'Post dated cheques': 'ni-cheque', 'Rent collection': 'ni-coin', 'Renewals': 'ni-renew', 'Maintenance and cleaning': 'ni-tool', 'Owner app': 'ni-phone', 'Tenant app': 'ni-phone', 'Payment schedules': 'ni-cal', 'Unit inventory': 'ni-unit', 'Sales offers': 'ni-doc', 'Reservations': 'ni-key', 'SPA and Oqood': 'ni-reg', 'Payment plans': 'ni-cal', 'Collections': 'ni-coin', 'Broker commissions': 'ni-paid', 'Enrollment requests': 'ni-users', 'Monthly fees': 'ni-coin', 'Fee reminders': 'ni-bell', 'Card payments': 'ni-card', 'Transfer slips': 'ni-doc', 'Sibling discounts': 'ni-star', 'Paid, pending and overdue': 'ni-paid', 'Parent view': 'ni-eye', 'Session calendar': 'ni-cal', 'Groups': 'ni-users', 'Venues and courts': 'ni-court', 'Coaches': 'ni-whistle', 'Kinds of broadcast': 'ni-cast', 'Templates': 'ni-rows', 'Emergency broadcast': 'ni-alert', 'Branches': 'ni-branch', 'Four statuses': 'ni-att', 'Mark all': 'ni-check', "The coach's day": 'ni-whistle', 'Attendance rate': 'ni-chart', 'Streaks': 'ni-star', 'Academy trends': 'ni-target', 'Stats from the session': 'ni-rows', 'Development reviews': 'ni-star', 'Session stats': 'ni-rows', 'Season totals': 'ni-chart', 'Game stats': 'ni-ball', 'Attendance and streaks': 'ni-att', 'Player home': 'ni-phone', 'All your tournaments': 'ni-trophy', 'Categories': 'ni-rows', 'Rosters': 'ni-users', 'Parent consent': 'ni-check', 'Tournament fees': 'ni-coin', 'Fixtures': 'ni-cal', 'Results': 'ni-trophy', 'A guide built in': 'ni-doc', 'Your booking page': 'ni-web', 'Venues': 'ni-court', 'Full or half court': 'ni-ball', 'Hourly slots': 'ni-clock', 'Card payment': 'ni-card', 'Free cancellation': 'ni-renew', 'One court calendar': 'ni-cal', 'My bookings': 'ni-phone'}

def tico(ic):
    return f'<span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#{ic}"/></svg></span>'

def inc(title, items):
    li = ''.join(f'<li tabindex="0">{tico(INC_IC.get(b, "ni-check"))}<b>{b}</b><span class="tip up">{t}</span></li>' for b, t in items)
    return f'        <div class="ft-inc"><h4 class="ft-sub">{title}<small>Hover or tap a tile for details</small></h4><ul>{li}</ul></div>'

def fig(src, alt, w, h, cos):
    # labels on the right half open to the left, so they never run off the screen
    c = ''.join(f'<p class="co{" l" if (l or x >= 60) else ""}" style="--x:{x}%;--y:{y}%" aria-hidden="true"><i></i><span>{t}</span></p>' for t, x, y, l in cos)
    shot = ' shot' if src.endswith('-hd.webp') else ''
    return (f'<div class="ft-fig"><div class="ft-pic rv{shot}"><img src="assets/{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></div>{c}</div>')

CH_KICK = {
    'lead-management': ('Every team', 'Lead Management'), 'brokerage-platform': ('Brokerages', 'Brokerage Platform'),
    'property-management': ('Property managers', 'Property Management'), 'developer-platform': ('Developers', 'Developer Platform'),
    'fees': ('Fees', 'Enrollment and payments'), 'schedules': ('Schedules', 'Calendar and broadcasts'),
    'attendance': ('Attendance', 'Marked by coaches'), 'progress': ('Progress', 'Reviews and stats'),
    'tournaments': ('Tournaments', 'Squads, consent, payment'), 'court-booking': ('Courts', 'Booking and payment'),
}

def panel(pid, on, h3, p, acts, figure, fl, ic):
    """one part of the product, shown in the scroll: words and steps on one side, the screen and what it includes on the other"""
    a, b = CH_KICK[pid]
    return (f'      <article class="prt" id="{pid}" aria-labelledby="h-{pid}">\n'
            f'        <div class="prt-a"><p class="prt-k"><b>{a}</b><span>{b}</span></p><h3 class="ft-h" id="h-{pid}">{h3}</h3><p class="prt-p">{p}</p><div class="ms-acts">{acts}</div>\n{fl}\n        </div>\n'
            f'        <div class="prt-b">{figure}\n{ic}\n        </div>\n      </article>')

def tabs(label, items, use_small=False):
    """the bar of part names that stays at the top while you scroll through the parts"""
    li = ''.join(f'<a href="#{pid}"{" class=\"on\" aria-current=\"true\"" if i == 0 else ""}>{small if use_small else big}</a>' for i, (pid, big, small) in enumerate(items))
    return f'      <nav class="prt-rail" aria-label="{label}">{li}</nav>'

HUB_AT = [(50, 9), (83, 22), (90, 50), (83, 78), (50, 91), (17, 78), (10, 50), (17, 22)]

def hub(name, logo, lw, lh, items):
    lines = ''.join(f'<line x1="50" y1="50" x2="{x}" y2="{y}"/>' for x, y in HUB_AT[:len(items)])
    nodes = '\n'.join(
        f'        <li class="hb-n" tabindex="0" style="--x:{x}%;--y:{y}%;--d:{i * 0.07:.2f}s">{tico(ic)}<h3>{h}</h3><span class="tip{" up" if y > 60 else ""}">{t}</span></li>'
        for i, ((ic, h, t), (x, y)) in enumerate(zip(items, HUB_AT)))
    return (f'    <div class="hub rv">\n      <svg class="hb-l" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">{lines}</svg>\n'
            f'      <div class="hb-c"><img src="assets/{logo}" alt="" width="{lw}" height="{lh}"><b>{name}</b></div>\n'
            f'      <ul class="hb-g">\n{nodes}\n      </ul>\n    </div>')

SU_IC = ['ni-eye', 'ni-down', 'ni-users', 'ni-phone']

def su(items, lines):
    st = ''.join(f'<li class="j-step">{tico(ic)}<h3 class="j-h">{a}</h3><p class="j-line">{ln}</p></li>' for (a, b, t), ln, ic in zip(items, lines, SU_IC))
    return f'    <ol class="jrny" data-jrny><li class="j-dot" aria-hidden="true"></li>{st}</ol>'

def faq(items):
    return '\n'.join(f'      <details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)

def head(mk, h2, lead, hid=None):
    idattr = f' id="{hid}"' if hid else ''
    lp = f'\n      <p class="lead">{lead}</p>' if lead else ''
    return (f'    <div class="ms-ih">\n      <div><p class="mk">{mk}</p><h2 class="h2"{idattr}>{h2}</h2></div>{lp}\n    </div>')

def demo(product, module, video=None, title=None):
    a = f'<a class="go" href="#contact" data-interest="{product}" data-module="{module}">See it in a demo</a>'
    if video:
        a += f'<button class="ms-play" type="button" data-video="videos/{video}" data-title="{title}" hidden>Watch a short tour</button>'
    return a

WA = '<a class="btn line" href="https://wa.me/971508750960" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-wa"/></svg>+971 50 875 0960</a>'

# ------------------------------------------------------------------ OPTIMA CRM
CRM_PB = [
    ('team', 'Every team', 'Leads wait for someone to notice them', 'Every lead goes to an agent the moment it arrives, by rotation, performance or area.', 'lead-management', 'Lead Management'),
    ('team', 'Every team', 'Nobody knows who followed up', 'Agents get follow up reminders, and managers see contact rate and workload for every agent.', 'lead-management', 'Lead Management'),
    ('brok', 'Brokerages', 'Every listing typed into every portal', 'Add it once and publish to Bayut, Property Finder and Dubizzle.', 'brokerage-platform', 'Brokerage Platform'),
    ('brok', 'Brokerages', 'Deals and commissions on spreadsheets', 'One pipeline, with sales offers, invoices and commissions tracked to payment.', 'brokerage-platform', 'Brokerage Platform'),
    ('pm', 'Property managers', 'Post dated cheques in a drawer', 'Every cheque recorded against its tenancy, and bounced cheques flagged.', 'property-management', 'Property Management'),
    ('pm', 'Property managers', 'Renewals noticed too late', 'A reminder before every lease runs out, and maintenance tracked for each unit.', 'property-management', 'Property Management'),
    ('dev', 'Developers', 'Availability out of date', 'Live unit inventory that your sales team and your brokers share.', 'developer-platform', 'Developer Platform'),
    ('dev', 'Developers', 'Payment plans followed by hand', 'SPA, Oqood, instalments, cheques and broker commission kept with each sale.', 'developer-platform', 'Developer Platform'),
]
CRM_G = [('all', 'All'), ('team', 'Every team'), ('brok', 'Brokerages'), ('pm', 'Property managers'), ('dev', 'Developers')]

CRM_PANELS = [
    dict(pid='lead-management', h3='Every lead goes to the right person.',
         p='Every lead from the portals, Facebook and Instagram, WhatsApp and your website goes to an agent the moment it arrives.',
         acts=demo('Optima CRM', 'Lead Management'),
         fig=fig('crm-leads-hd.webp', 'Optima CRM lead management dashboard: new inquiries by source with the agent each one went to, and the pipeline from lead to client', 1920, 890,
                 [('Leads not yet contacted', 19.5, 18.5, False), ('Where each lead came from', 46, 49.6, False), ('Pipeline by status', 72, 38.7, False), ('Why leads dropped out', 73, 79, True)]),
         flow=('How a lead moves through Optima CRM', [
             ('ni-lead', 'Lead arrives', 'From a portal, a Facebook or Instagram ad, WhatsApp or your website'),
             ('ni-inbox', 'One list', 'Every lead in one place, with its source'),
             ('ni-route', 'Assigned', 'To an agent by rotation, performance or area'),
             ('ni-phone', 'Follow up', 'Reminders on the agent\'s phone'),
             ('ni-funnel', 'Pipeline', 'Lead, qualified, prospect, client'),
             ('ni-chart', 'Manager\'s view', 'Contact rate and workload for each agent')]),
         inc=('What Lead Management includes', [
             ('Portal leads', 'Bayut, Property Finder and Dubizzle leads arrive on their own.'),
             ('Facebook and Instagram lead ads', 'Ad leads come straight into the CRM.'),
             ('WhatsApp and website forms', 'Enquiries from your website and WhatsApp in the same list.'),
             ('Automatic assignment', 'By rotation, performance or area, with no forwarding by hand.'),
             ('Follow up reminders', 'Agents are reminded who to call next.'),
             ('Contact rate by agent', 'Leads assigned, not yet contacted and workload for every agent.'),
             ('Account pipeline', 'Lead, qualified, prospect and client, for one agent or the whole team.'),
             ('Why leads were lost', 'See why accounts dropped out, such as lost to a competitor or waiting for a price drop.'),
             ('WhatsApp inbox', 'Conversations with your leads, inside the CRM.'),
             ('Campaigns', 'WhatsApp, email and Meta ads campaigns from the CRM.'),
             ('Tasks and meetings', 'Each agent\'s schedule for today, tomorrow and the week.'),
             ('Action centre', 'Rules you set flag the accounts that need attention.')])),
    dict(pid='brokerage-platform', h3='List once and publish to the portals.',
         p='List once, publish to Bayut, Property Finder and Dubizzle, and follow every deal through to commission.',
         acts=demo('Optima CRM', 'Brokerage Platform', 'brokerage.mp4', 'Brokerage Platform'),
         fig=fig('crm-listings-hd.webp', 'Optima CRM listing management: each listing live, in draft or refused on Property Finder, Bayut and Dubizzle, with the leads each portal brought', 1880, 860,
                 [('Needs action, ending soon, live', 59.5, 25.3, False), ('Why a portal refused it', 53.2, 87.8, False), ('Leads by portal', 81, 50.5, False)]),
         flow=('From listing to commission', [
             ('ni-unit', 'Listing added', 'Once, with its photos and details'),
             ('ni-list', 'Published', 'To Bayut, Property Finder and Dubizzle'),
             ('ni-lead', 'Leads come in', 'Into the same system, ready to assign'),
             ('ni-doc', 'Sales offer', 'Sent to the client from the system'),
             ('ni-funnel', 'Deal', 'Tracked through the pipeline'),
             ('ni-coin', 'Commission', 'Invoiced and tracked to payment')]),
         inc=('What Brokerage Platform includes', [
             ('One listing hub', 'Every property in one place, for sale or for rent.'),
             ('Portal publishing', 'Publish to Bayut, Property Finder and Dubizzle from one screen.'),
             ('Status on every portal', 'Live, draft, ending or refused, with the reason a portal gives.'),
             ('Leads by portal', 'How many leads each listing brought from each portal.'),
             ('Deal pipeline', 'Every deal and its stage, for each agent.'),
             ('Digital sales offers', 'Send offers to clients from the system.'),
             ('Finance', 'Invoices, payments, bills and an accounting ledger.'),
             ('Commission tracking', 'Commissions followed through to payment.'),
             ('Agent activity', 'What each agent did, so managers can coach.'),
             ('Campaigns', 'WhatsApp, email and Meta ads campaigns to your contacts.'),
             ('Listings on mobile', 'Agents search properties by status, type and bedrooms on their phone.'),
             ('Calendar and tasks', 'Meetings and tasks for every agent, in one calendar.')])),
    dict(pid='property-management', h3='Tenancies, Ejari and cheques in one place.',
         p='Tenancy contracts, Ejari, cheques and renewals for every unit, with apps for your owners and tenants.',
         acts=demo('Optima CRM', 'Property Management', 'property-management.mp4', 'Property Management'),
         fig=fig('crm-contracts-hd.webp', 'Optima CRM property management: tenancy contracts with period, contract value, amount collected, approval and lifecycle', 1900, 876,
                 [('Approval before it goes live', 69.3, 16, False), ('Payment frequency', 11.6, 51.6, False), ('Collected against the contract', 68.4, 39.3, False)]),
         flow=('A tenancy from start to renewal', [
             ('ni-doc', 'Contract', 'Unit, tenant, owner, period and rent'),
             ('ni-check', 'Approved', 'Checked and approved before it goes live'),
             ('ni-reg', 'Ejari', 'Recorded with the contract'),
             ('ni-cheque', 'Cheques', 'Every post dated cheque recorded'),
             ('ni-coin', 'Collected', 'Against the contract value, bounced cheques flagged'),
             ('ni-renew', 'Renewal', 'Reminder before the lease runs out')]),
         inc=('What Property Management includes', [
             ('Tenancy contracts', 'Unit, tenant, owner, period and contract value on every contract.'),
             ('Lease quotations', 'Quote a lease to a tenant before the contract.'),
             ('Management agreements', 'The agreement with each owner, kept with their units.'),
             ('Approvals', 'Contracts, agreements, maintenance and payments go for approval, and come back when a correction is needed.'),
             ('Ejari', 'Ejari details kept with each tenancy.'),
             ('Post dated cheques', 'Every cheque recorded, and bounced cheques flagged.'),
             ('Rent collection', 'Rent invoiced and collected against each contract.'),
             ('Renewals', 'Reminders before a lease runs out.'),
             ('Maintenance and cleaning', 'Work orders for each unit, with who pays and who does the job.'),
             ('Owner app', 'Payouts, statements, documents and repairs waiting for the owner\'s decision.'),
             ('Tenant app', 'Lease, cheques and Ejari, card payments and maintenance requests.'),
             ('Payment schedules', 'The payment frequency for each contract, such as quarterly.')])),
    dict(pid='developer-platform', h3='Every unit, reservation and payment plan.',
         p='Live unit inventory, reservations and payment plans, so your sales team and your brokers see the same picture.',
         acts=demo('Optima CRM', 'Developer Platform', 'developer-platform.mp4', 'Developer Platform'),
         fig=fig('crm-inventory-hd.webp', 'Optima CRM developer platform: project inventory floor by floor, with each unit available, on hold, reserved or sold', 1884, 948,
                 [('Every unit\'s status', 51.5, 52.7, False), ('Holds that expire', 80.9, 61, True), ('Late payments flagged', 80.6, 87.8, True)]),
         flow=('An off plan sale', [
             ('ni-unit', 'Unit available', 'Live in the project inventory'),
             ('ni-doc', 'Sales offer', 'Sent to the buyer, directly or through a broker'),
             ('ni-key', 'Reservation', 'The unit is held for the buyer'),
             ('ni-reg', 'SPA and Oqood', 'Kept with the sale'),
             ('ni-cal', 'Payment plan', 'Instalments invoiced and tracked, cheques included'),
             ('ni-coin', 'Broker commission', 'Tracked for the agency that brought the buyer')]),
         inc=('What Developer Platform includes', [
             ('Unit inventory', 'Every unit in every project, floor by floor, with its price, scheme and status.'),
             ('Sales offers', 'Offers for a unit, sent to the buyer directly or through a broker.'),
             ('Reservations', 'Units held for a buyer, with the date each hold expires.'),
             ('SPA and Oqood', 'Kept with each sale.'),
             ('Payment plans', 'The instalment schedule for each sale, with post dated cheques.'),
             ('Collections', 'Collected, overdue and due in the next 30 days, for each project.'),
             ('Approvals', 'Reservations, offers, sales and payments approved, sent back or rejected.'),
             ('Broker commissions', 'Commission for the brokers who bring buyers, tracked for each sale.')])),
]

UB = 'srsaaraasraaaasrsaaarsaaaraaaasraaaraasraaarsaaa'  # starting states for the illustration: available, reserved, sold
assert len(UB) == 48
DV = ('<div class="ft-pic dv"><div><small>Developer Platform</small><p class="dv-h">Live availability, shared by your sales team and your brokers</p>'
      '<ul class="dv-k"><li>Available</li><li class="r">Reserved</li><li class="s">Sold</li></ul><p class="dv-n">Illustration</p></div>'
      '<div class="ub" data-ub aria-hidden="true">' + ''.join('<i class="%s"></i>' % {'a': '', 'r': 'r', 's': 's'}[c] if c != 'a' else '<i></i>' for c in UB) + '</div></div>')

APPS = [
    ('app-agents', 'Agents', 'Optima CRM app', 'For agents', 'Every inquiry on the agent\'s phone',
     'Agents see each inquiry the moment it is assigned, call or WhatsApp in one tap, and match properties to what the client wants.',
     [('app-agent-inquiry.webp', 'An inquiry in the agent app: status, rating, tags, and quick response, call and WhatsApp buttons'),
      ('app-agent-inquiries.webp', 'The agent app inquiry list: status, source, assigned agent and last activity for each inquiry'),
      ('app-agent-match.webp', 'Property requirements in the agent app, with Save and Match Properties')],
     ['Status, source and the last activity for every inquiry', 'Call, WhatsApp or send a saved reply in one tap', 'Record what the client wants and match properties to it', 'Their own leads, or the whole team\'s']),
    ('app-owners', 'Owners', 'Owner app', 'For owners', 'Owners see their money without calling',
     'Landlords you manage see what they have been paid, every statement and every unit, and decide on repairs before work starts.',
     [('app-owner-unit.webp', 'The owner app: a vacant unit with asking rent and viewings this month'),
      ('app-owner-home.webp', 'The owner app: paid to you this year, next payout, occupancy and a repair waiting for a decision'),
      ('app-owner-money.webp', 'The owner app: payouts and monthly statements')],
     ['What has been paid out this year, and the next payout', 'A statement for every month', 'Repairs wait for the owner\'s decision before work starts', 'Occupancy, vacancies and viewings for every unit']),
    ('app-tenants', 'Tenants', 'Tenant app', 'For tenants', 'Tenants pay and report from the app',
     'Tenants see their lease, cheques and Ejari, pay what is due by card and follow every maintenance request from the first message to the visit.',
     [('app-tenant-payments.webp', 'The tenant app: rent, amount due and every cheque cleared, returned or upcoming'),
      ('app-tenant-home.webp', 'The tenant app: days left on the lease, next cheque and Ejari status'),
      ('app-tenant-request.webp', 'A maintenance request in the tenant app: visit booked, with progress from request to confirmation')],
     ['Days left on the lease, the next cheque and Ejari status', 'Every cheque, cleared, returned or upcoming', 'Pay what is due by card', 'Maintenance requests with visit times and progress']),
]

def apps():
    """all three apps side by side, so nobody has to click to find the owner and tenant apps"""
    cols = []
    for i, (pid, t, sub, who, h3, p, phones, items) in enumerate(APPS):
        li = ''.join(f'<li>{x}</li>' for x in items)
        im = ''.join(f'<img class="ph{j}" src="assets/{f}" alt="{alt}" width="640" height="1340" loading="lazy">' for j, (f, alt) in enumerate(phones))
        cols.append(f'      <article class="app-c" id="{pid}"><div class="app-st rv">{im}</div><p class="app-who">{who} · {sub}</p><h3 class="ft-h">{h3}</h3><ul class="app-l">{li}</ul></article>')
    return (f'<section class="sec apps" aria-labelledby="crmApps">\n  <div class="wrap">\n'
            + head('Mobile apps', 'An app for agents, owners and tenants', '', 'crmApps')
            + '\n    <div class="app-g">\n' + '\n'.join(cols) + '\n    </div>\n  </div>\n</section>\n')

CRM_AX = [
    ('ni-chart', 'Dashboards', 'Live figures for sales, rentals and operations, for the whole company or one agent.'),
    ('ni-users', 'Agent performance', 'Leads assigned, leads not yet contacted, contact rate and workload for every agent.'),
    ('ni-bell', 'Reminders', 'Follow ups and lease renewals flagged before they are missed.'),
    ('ni-check', 'Approvals', 'Contracts go for approval, and come back when a correction is needed.'),
    ('ni-lock', 'Roles and access', 'Admins, managers and agents each see what their job needs.'),
    ('ni-phone', 'Mobile apps', 'The agent app on iPhone and Android, and apps for your owners and tenants.'),
    ('ni-down', 'Your data moved in', 'Contacts and listings imported from your spreadsheets during setup.'),
    ('ni-reg', 'Your data stays yours', 'Each client\'s data is kept separate, and it belongs to you.'),
]

CRM_SU = [
    ('Walkthrough', 'See it with your own examples', 'We show you Optima CRM using examples from your business, agree which parts you need and send a quote in AED.'),
    ('Setup', 'Your data and lead sources connected', 'We import your contacts and listings, connect your portals, lead ads and website forms, and set up your users and assignment rules.'),
    ('Training', 'Your team ready on day one', 'Agents learn the mobile app and managers learn the dashboards, before you switch over.'),
    ('Support', 'With you after go live', 'Our Dubai team answers on WhatsApp, email and phone, and you get regular product updates.'),
]

CRM_FAQ = [
    ('Which portals and lead sources does Optima CRM connect to?', 'In the UAE, Bayut, Property Finder and Dubizzle, as well as Facebook and Instagram lead ads, WhatsApp and the forms on your website. Leads from all of them arrive in one list and are assigned automatically. In other markets, ask us about the portals you use.'),
    ('How are leads assigned to agents?', 'By rules you set: in rotation, by performance or by area. A lead goes to an agent as soon as it arrives, and managers see which leads have not been contacted yet.'),
    ('Can managers see what each agent is doing?', 'Yes. For every agent you see leads assigned, leads not yet contacted, contact rate and workload, and the pipeline from lead to client for any month.'),
    ('Can we send sales offers and raise invoices?', 'Yes. Brokerage Platform sends digital sales offers, tracks each deal through the pipeline, raises invoices and follows commissions through to payment.'),
    ('Does it handle Ejari, cheques and renewals?', 'Yes. Property Management keeps tenancy contracts, Ejari, cheques and renewal dates for every unit, flags bounced cheques and reminds you before a lease runs out.'),
    ('Does it track maintenance and cleaning?', 'Yes. Maintenance and cleaning requests are tracked as tickets for each unit, alongside its tenancy.'),
    ('Does it work for off plan sales?', 'Yes. The Developer Platform keeps live unit inventory, sales offers, reservations, SPA and Oqood, payment plans and broker commissions for each project, so your team and your brokers see the same availability.'),
    ('Can we start with one part and add more later?', 'Yes. Lead Management, Brokerage Platform, Property Management and Developer Platform share the same contacts, properties and users, so you can start with one and switch on more when you are ready.'),
    ('Can you move our data from spreadsheets?', 'Yes. Importing your contacts and listings is part of setup, done by our Dubai team, together with connecting your lead sources and setting up your users.'),
    ('Does it work on mobile?', 'Yes. Agents have the Optima CRM app on iPhone and Android alongside the web system, with every inquiry, saved WhatsApp replies and property matching.'),
    ('Do owners and tenants get an app?', 'Yes. Owners see their payouts, statements, documents and any repair waiting for their decision. Tenants see their lease, cheques and Ejari, pay what is due by card and send maintenance requests they can follow.'),
    ('Who owns our data?', 'Your data belongs to you. Each client\'s data is kept separate, and access is by role, so people only see what their job needs.'),
    ('Do you serve real estate companies outside the UAE?', 'Yes. We serve Saudi Arabia and the GCC from Dubai. In Spain and across Europe, Optima CRM is served by OptimaSys in Marbella, part of the Optima group.'),
    ('How is it priced?', 'It depends on which parts you use and the size of your team. Book a demo and we will send you a quote in AED.'),
]

def crm_body():
    ps = []
    for i, d in enumerate(CRM_PANELS):
        figure = d['fig']
        ps.append(panel(d['pid'], i == 0, d['h3'], d['p'], d['acts'], figure, flow(*d['flow']), inc(*d['inc'])))
    tb = tabs('Parts of Optima CRM', [
        ('lead-management', 'Every team', 'Lead Management'), ('brokerage-platform', 'Brokerages', 'Brokerage Platform'),
        ('property-management', 'Property managers', 'Property Management'), ('developer-platform', 'Developers', 'Developer Platform')], True)
    return f'''<section class="sec" aria-labelledby="crmPb">
  <div class="wrap">
{head('Problems it solves', 'From spreadsheets and group chats to one system', 'Drag the line to compare the two.', 'crmPb')}
{cmp('Optima CRM', CRM_BEFORE, CRM_AFTER, CRM_PAIRS, 'Each part is shown in detail below.')}
  </div>
</section>

<section class="sec ft-sec" aria-labelledby="crmParts">
  <div class="wrap">
{head('Inside Optima CRM', 'Every part of Optima CRM, in detail', 'Scroll through every part, or jump to yours.', 'crmParts')}
    <div class="prts" data-prt>
{tb}
{chr(10).join(ps)}
    </div>
  </div>
</section>

{apps()}
<section class="sec ax" aria-labelledby="crmAx">
  <div class="wrap">
{head('In every part', 'Built into the whole system', 'Comes with every part you use.', 'crmAx')}
{hub('Optima CRM', 'optima-crm-logo.webp', 112, 111, CRM_AX)}
  </div>
</section>

<section class="sec crm-clients" aria-labelledby="crmClients">
  <div class="wrap">
    <div class="clients-head">
      <div><p class="mk">Our clients</p><h2 class="h2" id="crmClients">Real estate companies that run on Optima CRM</h2></div>
      <p class="lead">Brokerages and agencies in Dubai, Sharjah and Ajman.</p>
    </div>
    {{{{CLIENTS}}}}
    {{{{TESTIMONIALS}}}}
  </div>
</section>
<style>.crm-clients{{padding-bottom:0}}</style>

<section class="sec su" aria-labelledby="crmSu">
  <div class="wrap">
{head('Getting started', 'How we set up Optima CRM for you', 'Done with you by our Dubai team.', 'crmSu')}
{su(CRM_SU, ['Your own examples, then a quote in AED', 'Data imported, portals and lead ads connected', 'Agents and managers ready before you switch', 'WhatsApp, email and phone, plus updates'])}
  </div>
</section>

<section class="sec">
  <div class="wrap faq-grid">
    <div><p class="mk">Questions</p><h2 class="h2">Questions about Optima CRM</h2><p class="lead">Anything else, ask our Dubai team on WhatsApp. A person replies.</p>{WA}</div>
    <div class="faq">
{faq(CRM_FAQ)}
    </div>
  </div>
</section>
</div>
'''

# ------------------------------------------------------------------ ATHLEO
ATH_PB = [
    ('fees', 'Fees', 'Chasing fees one parent at a time', 'Fees are created every month, and parents who owe get a reminder.', 'fees', 'Fees'),
    ('fees', 'Fees', 'Transfer slips scattered across chats', 'Parents pay by card or upload the slip in the app, and you approve it.', 'fees', 'Fees'),
    ('sched', 'Schedules', 'Parents asking if training is on', 'Every session, with its venue and court, in the app for parents and players.', 'schedules', 'Schedules'),
    ('sched', 'Broadcasts', 'Changes lost in group chats', 'Cancellations, venue changes and safety alerts reach every family at once.', 'schedules', 'Broadcasts'),
    ('att', 'Attendance', 'Attendance on paper', 'Coaches mark it on their phone, and parents see it straight away.', 'attendance', 'Attendance'),
    ('prog', 'Progress', 'No record of each player\'s progress', 'Development reviews, season stats and attendance streaks for every player.', 'progress', 'Progress'),
    ('tour', 'Tournaments', 'Tournament forms and cash', 'Consent and payment in the app, with rosters, fixtures and results in one place.', 'tournaments', 'Tournaments'),
    ('court', 'Courts', 'Courts empty when you are not training', 'Customers book and pay by card for your free hours, on your own booking page.', 'court-booking', 'Court booking'),
]
ATH_G = [('all', 'All'), ('fees', 'Fees'), ('sched', 'Schedules'), ('att', 'Attendance'), ('prog', 'Progress'), ('tour', 'Tournaments'), ('court', 'Courts')]

ATH_PANELS = [
    dict(pid='fees', h3='Monthly fees without the chasing.',
         p='Families join with one link, get monthly fee reminders and pay by card or transfer slip.',
         acts=demo('Athleo', 'Enrollment and fees', 'athleo.mp4', 'Athleo'),
         fig=fig('ath-panel-fees.webp', 'Athleo sports academy software: monthly fees and payments on the web and on a phone', 1600, 721,
                 [('Collected this month', 21.8, 39.5, False), ('What parents see', 64.8, 47, True), ('Approve a transfer slip', 57.5, 80.5, True)]),
         flow=('A month of fees', [
             ('ni-link', 'Family joins', 'With one link, approved by you'),
             ('ni-doc', 'Fee created', 'Every month, for each player'),
             ('ni-bell', 'Reminder', 'Sent to parents with fees due'),
             ('ni-card', 'Payment', 'By card, or a transfer slip uploaded in the app'),
             ('ni-check', 'Approved', 'You approve or reject the slip'),
             ('ni-chart', 'Up to date', 'Collected, outstanding and collection rate')]),
         inc=('What fees and enrollment include', [
             ('Enrollment requests', 'New families apply, and you approve them.'),
             ('Monthly fees', 'Created every month for each player.'),
             ('Fee reminders', 'Sent to parents with fees due.'),
             ('Card payments', 'Parents pay by card in the app.'),
             ('Transfer slips', 'Parents upload the slip, and you approve or reject it.'),
             ('Sibling discounts', 'A discount for brothers and sisters.'),
             ('Paid, pending and overdue', 'Every fee by status, for any month.'),
             ('Parent view', 'What each family owes, and their payment history.')])),
    dict(pid='schedules', h3='One calendar, one message to everyone.',
         p='Every session in one calendar, and one message to every family when plans change.',
         acts=demo('Athleo', 'Schedules and broadcasts'),
         fig=fig('ath-panel-calendar.webp', 'Athleo academy session calendar on the web, and a broadcast to families on a phone', 1600, 721,
                 [('Month, week, day or list', 45.6, 34, True), ('Kinds of broadcast', 66.4, 59, True), ('Ready templates', 66.4, 82, True)]),
         flow=('When plans change', [
             ('ni-cal', 'Session planned', 'Group, venue, court and time'),
             ('ni-eye', 'In everyone\'s app', 'Parents and players see the schedule'),
             ('ni-alert', 'Plans change', 'A session is cancelled or moved'),
             ('ni-cast', 'Broadcast', 'Cancellation, venue change or safety alert'),
             ('ni-users', 'Everyone told', 'Every family in the group, at once')]),
         inc=('What schedules and broadcasts include', [
             ('Session calendar', 'By month, week, day or as a list.'),
             ('Groups', 'Sessions for each group, such as boys under 12.'),
             ('Venues and courts', 'Every session shows where it takes place.'),
             ('Coaches', 'Each session shows its coach.'),
             ('Kinds of broadcast', 'General, cancellation, venue change and safety alert.'),
             ('Templates', 'Ready messages for the updates you send most.'),
             ('Emergency broadcast', 'One button on the dashboard.'),
             ('Branches', 'Sessions for one branch or all of them.')])),
    dict(pid='attendance', h3='Attendance marked from the side of the court.',
         p="Coaches mark attendance from today's session, and parents see it straight away.",
         acts=demo('Athleo', 'Attendance'),
         fig=fig('ath-panel-attendance.webp', 'A coach marking attendance in the Athleo academy app', 1600, 721,
                 [('Mark the whole group', 37.5, 66, False), ('Present, late, absent or excused', 37.5, 77, False), ('From today\'s session', 69, 65, False)]),
         flow=('One session', [
             ('ni-whistle', 'Session starts', 'Today\'s sessions on the coach\'s phone'),
             ('ni-att', 'Coach marks', 'Present, late, absent or excused'),
             ('ni-eye', 'Parents see it', 'Straight away, in the app'),
             ('ni-target', 'Streaks update', 'Each player\'s rate and streak'),
             ('ni-chart', 'You see trends', 'Attendance across the academy')]),
         inc=('What attendance includes', [
             ('Four statuses', 'Present, late, absent or excused.'),
             ('Mark all', 'Mark the whole group at once, then change the few who differ.'),
             ('The coach\'s day', 'Today\'s sessions, groups and players on the coach\'s phone.'),
             ('Parent view', 'Every session their child attended or missed.'),
             ('Attendance rate', 'For every player, with present, absent and late counts.'),
             ('Streaks', 'How many sessions in a row each player has attended.'),
             ('Academy trends', 'Attendance percentages across the academy.'),
             ('Stats from the session', 'Coaches open stats from the same session card.')])),
    dict(pid='progress', h3='Every player\'s progress, in one place.',
         p='Coach ratings and session stats, with season totals for players and parents.',
         acts=demo('Athleo', 'Coaching and progress'),
         fig=fig('ath-panel-streaks.webp', 'A player\'s season stats and attendance streak in the Athleo app', 1600, 721,
                 [('Season stats for every player', 49, 13, False), ('Attendance streak', 74, 35, False)]),
         flow=('Through the season', [
             ('ni-whistle', 'Session', 'The coach records stats'),
             ('ni-star', 'Report cycle', 'The coach writes a development review'),
             ('ni-chart', 'Stats', 'Season totals and per game averages'),
             ('ni-target', 'Streak', 'Attendance rate and sessions in a row'),
             ('ni-trophy', 'Next match', 'In the player\'s app')]),
         inc=('What progress includes', [
             ('Development reviews', 'Coaches rate each player for the report cycle.'),
             ('Session stats', 'Recorded by the coach from the session.'),
             ('Season totals', 'Or switch to per game averages.'),
             ('Game stats', 'Such as points, assists, rebounds and steals.'),
             ('Attendance and streaks', 'Every player\'s rate and run of sessions.'),
             ('Player home', 'Next match, streak and progress when they open the app.'),
             ('Parent view', 'Each child\'s sessions and progress in one place.')])),
    dict(pid='tournaments', h3='Consent and payment, in the app.',
         p='Categories, rosters, fees, fixtures and results, with parent consent and payment in the app.',
         acts=demo('Athleo', 'Tournaments'),
         fig=fig('ath-panel-tournament.webp', 'Athleo tournament management with squads and fixtures', 1600, 721,
                 [('Upcoming or completed', 29.5, 41, False), ('Create a tournament', 70, 24.5, False), ('Next match for players', 35.5, 80, True)]),
         flow=('A tournament', [
             ('ni-trophy', 'Create', 'Dates, venue and sport'),
             ('ni-users', 'Categories and rosters', 'Squads by age group'),
             ('ni-check', 'Consent and fees', 'Parents say yes and pay in the app'),
             ('ni-cal', 'Fixtures', 'Opponent, time and venue for every match'),
             ('ni-star', 'Results', 'Recorded as the tournament runs')]),
         inc=('What tournaments include', [
             ('All your tournaments', 'Upcoming and completed, with past ones archived.'),
             ('Categories', 'Squads by age group.'),
             ('Rosters', 'Who is playing in each squad.'),
             ('Parent consent', 'Given in the app, so you see who has said yes.'),
             ('Tournament fees', 'Paid in the app.'),
             ('Fixtures', 'Opponent, time and venue for every match.'),
             ('Results', 'Recorded as the tournament runs.'),
             ('A guide built in', 'Step by step help for setting up a tournament.')])),
    dict(pid='court-booking', h3='Rent the hours you are not training.',
         p='A booking page where customers pick a court and an hourly slot and pay by card, with no app to download.',
         acts=demo('Athleo', 'Court booking'),
         fig=fig('ath-panel-booking.webp', 'Athleo court booking on the web and on a phone', 1600, 721,
                 [('Your own booking page', 41.5, 20.6, False), ('Training and bookings together', 66, 92, True)]),
         flow=('A court booking', [
             ('ni-link', 'Booking page', 'Your own page, no app needed'),
             ('ni-court', 'Choose', 'Venue, court, full or half, and time'),
             ('ni-card', 'Pay', 'By card, with VAT shown in the total'),
             ('ni-cal', 'In your calendar', 'Next to your training sessions'),
             ('ni-renew', 'Change of plan', 'Free cancellation until your cut off, refunded to the card')]),
         inc=('What court booking includes', [
             ('Your booking page', 'Customers book on the web, with no app.'),
             ('Venues', 'Customers choose the venue.'),
             ('Full or half court', 'And which court.'),
             ('Hourly slots', 'One or several in a row.'),
             ('Card payment', 'With VAT included in the total.'),
             ('Free cancellation', 'Until a cut off you set, refunded to the card.'),
             ('One court calendar', 'Training and bookings side by side.'),
             ('My bookings', 'Customers see the courts they have booked.')])),
]

ATH_AX = [
    ('ni-chart', 'Owner dashboard', 'Players, coaches, groups, today\'s sessions and this month\'s fees at a glance.'),
    ('ni-coin', 'Revenue overview', 'Collected against expected, month by month, with your collection rate.'),
    ('ni-branch', 'Branches', 'Work in one branch or see all of them together.'),
    ('ni-alert', 'Emergency broadcast', 'One button on the dashboard to reach every family at once.'),
    ('ni-rows', 'Audit log', 'A record of who changed what, and when.'),
    ('ni-bell', 'Notifications', 'Parents, players and coaches are told in the app when something changes.'),
    ('ni-web', 'Phone and web', 'The app on iPhone and Android, and a web dashboard for the office.'),
    ('ni-ball', 'Any sport', 'Built for football, basketball and other youth sports.'),
]

ATH_SU = [
    ('Walkthrough', 'See it for your academy', 'We show you Athleo, agree which parts your academy needs and send a quote in AED.'),
    ('Setup', 'Your academy ready to go', 'We import your players and set up your groups, coaches, schedules and fees, and your booking page if you rent courts.'),
    ('Training', 'Coaches and office ready', 'Coaches learn attendance and stats, and your office learns fees, approvals and broadcasts.'),
    ('Support', 'With you after go live', 'Families are invited, and our Dubai team stays with you on WhatsApp, email and phone, with regular product updates.'),
]

ATH_FAQ = [
    ('What does Athleo do?', 'Athleo runs the day to day of a sports academy: enrollment, monthly fees, schedules, broadcasts, attendance, player progress, tournaments and court booking, with one app for owners, coaches, parents and players.'),
    ('Which sports does Athleo work for?', 'Football, basketball and other youth sports, with groups and sessions set up the way your academy trains.'),
    ('How do parents pay?', 'By card in the app, or by uploading a transfer slip that you approve.'),
    ('Do families with more than one child get one view?', 'Yes. Parents see all their children in one place, and you can give a sibling discount.'),
    ('How do coaches mark attendance?', 'From today\'s session in the app: present, late, absent or excused for each player, or the whole group at once. Parents see it straight away.'),
    ('Can we send urgent messages to every family?', 'Yes. Broadcasts go to every family at once, with types for cancellations, venue changes and safety alerts, and there is an emergency broadcast button on the dashboard.'),
    ('Can we run more than one branch?', 'Yes. You can work in one branch or see all of them together.'),
    ('Can we rent out our courts?', 'Yes. With court booking, customers book and pay for your free hours online, without downloading the app.'),
    ('Where is our data kept?', 'Athleo is hosted in the UAE. Your data belongs to you, each academy\'s data is kept separate, and people only see what their role allows.'),
    ('Which devices does it run on?', 'iPhone, Android and the web, with the same app for owners, coaches, parents and players.'),
    ('Do you set it up for us?', 'Yes. Our Dubai team imports your players, sets up your groups and fees, and shows your coaches how it works before you go live.'),
    ('How is it priced?', 'It depends on which parts you use and the size of your academy. Book a demo and we will send you a quote in AED.'),
]

ROLES = '''<style>
.roles-grid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:clamp(32px,5vw,72px);align-items:center}
.roles-pic{aspect-ratio:1600/730;background:var(--tint)}
.roles-pic img{width:100%;height:100%;object-fit:cover}
.roles .h2{margin-top:16px}
.roles dl{margin-top:26px;border-top:1px solid var(--ink)}
.roles dl div{display:grid;grid-template-columns:110px minmax(0,1fr);gap:4px 16px;padding:13px 0;border-bottom:1px solid var(--line)}
.roles dt{font-family:var(--disp);font-size:16px}
.roles dd{font-size:15px;line-height:1.5;color:var(--text)}
@media(max-width:899px){.roles-grid{grid-template-columns:minmax(0,1fr)}}
</style>
<section class="sec roles">
  <div class="wrap roles-grid">
    <div class="roles-pic sl rv"><img src="assets/ath-roles.webp" alt="The Athleo academy app on four phones: the owner's dashboard, a coach's day, a parent's requests and a player's progress" width="1600" height="730" loading="lazy"></div>
    <div>
      <p class="mk">One app</p>
      <h2 class="h2">One academy app for everyone</h2>
      <dl>
        <div><dt>Owners</dt><dd>Players, coaches, today's sessions and the month's fees at a glance. Approve new families and send broadcasts.</dd></div>
        <div><dt>Coaches</dt><dd>Today's sessions, attendance, stats and development reviews.</dd></div>
        <div><dt>Parents</dt><dd>All their children in one place, with fees, sessions, tournaments and messages from the academy.</dd></div>
        <div><dt>Players</dt><dd>Sessions, their next match, stats and their attendance streak.</dd></div>
      </dl>
    </div>
  </div>
</section>
'''

def ath_body():
    ps = []
    for i, d in enumerate(ATH_PANELS):
        ps.append(panel(d['pid'], i == 0, d['h3'], d['p'], d['acts'], d['fig'], flow(*d['flow']), inc(*d['inc'])))
    tb = tabs('Parts of Athleo', [
        ('fees', 'Fees', 'Enrollment and payments'), ('schedules', 'Schedules', 'Calendar and broadcasts'),
        ('attendance', 'Attendance', 'Marked by coaches'), ('progress', 'Progress', 'Reviews and stats'),
        ('tournaments', 'Tournaments', 'Squads, consent, payment'), ('court-booking', 'Courts', 'Booking and payment')])
    return f'''<section class="sec" aria-labelledby="athPb">
  <div class="wrap">
{head('Problems it solves', 'From group chats and paper to one academy app', 'Drag the line to compare the two.', 'athPb')}
{cmp('Athleo', ATH_BEFORE, ATH_AFTER, ATH_PAIRS, 'Each part is shown in detail below.')}
  </div>
</section>

<section class="sec ft-sec" aria-labelledby="athParts">
  <div class="wrap">
{head('Inside Athleo', 'Everything your academy runs on, in detail', 'Scroll through every part, or jump to yours.', 'athParts')}
    <div class="prts" data-prt>
{tb}
{chr(10).join(ps)}
    </div>
  </div>
</section>
{ROLES}
<section class="sec ax" aria-labelledby="athAx">
  <div class="wrap">
{head('Across the academy', 'Run the whole academy from one place', 'Comes with every part you use.', 'athAx')}
{hub('Athleo', 'athleo-mark.webp', 112, 88, ATH_AX)}
  </div>
</section>

<section class="sec su" aria-labelledby="athSu">
  <div class="wrap">
{head('Getting started', 'How we set up Athleo for your academy', 'Done with you by our Dubai team.', 'athSu')}
{su(ATH_SU, ['Your academy, then a quote in AED', 'Players, groups, schedules and fees set up', 'Coaches and office ready before families join', 'Families invited, our Dubai team on call'])}
  </div>
</section>

<section class="sec">
  <div class="wrap faq-grid">
    <div><p class="mk">Questions</p><h2 class="h2">What academy owners ask us</h2><p class="lead">Anything else, ask our Dubai team on WhatsApp.</p>{WA}</div>
    <div class="faq">
{faq(ATH_FAQ)}
    </div>
  </div>
</section>
</div>
'''

if __name__ == '__main__':
    # rebuild the generated part of the two product pages, from their problems section to the end
    import os
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    for f, mark, body in (('parts/30_crm.html', '<section class="sec" aria-labelledby="crmPb">', crm_body),
                          ('parts/40_athleo.html', '<section class="sec" aria-labelledby="athPb">', ath_body)):
        s = open(f).read()
        open(f, 'w').write(s[:s.index(mark)] + body())
    # prose check: no em dashes or spaced hyphens in visible copy
    for f in ('parts/30_crm.html', 'parts/40_athleo.html'):
        t = re.sub(r'<(style|script)[^>]*>.*?</\1>', '', open(f).read(), flags=re.S)
        t = re.sub(r'<[^>]+>', ' ', t)
        for bad in ('\u2014', '\u2013', ' - '):
            assert bad not in t, (f, bad)
    print('product pages written')
