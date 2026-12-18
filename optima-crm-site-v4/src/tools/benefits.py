"""What each part does for the customer: main features and their benefits, in words only.

No screens and no interface anywhere on the site (Ali, 16 Dec 2026): competitors copy what they can see.
Every line here comes from the approved feature list of the company page (source.py) or, for Ask Optima,
from what the assistant itself says in Optima CRM. No numbers or results are claimed.
"""

# (icon, benefit headline, one line, [what it includes])
MAIN = {
    'lead-management': [
        ('inbox', 'Every lead in one list', 'Portal, ad, WhatsApp and website leads land in one place, so none is lost between inboxes.',
         ['Bayut, Property Finder and Dubizzle leads', 'Facebook and Instagram lead ads', 'WhatsApp and website forms']),
        ('route', 'The right agent, straight away', 'Leads are shared out by rotation, performance or area, with no forwarding by hand.',
         ['Automatic assignment']),
        ('bell', 'Nobody forgets to call back', 'Agents are reminded who to call next, and every meeting and task is in their day.',
         ['Follow up reminders', 'Tasks and meetings']),
        ('chart', 'Managers see who is behind', 'Leads assigned, not yet contacted and workload for every agent, so you can step in early.',
         ['Contact rate by agent', 'Action centre']),
        ('funnel', 'Know what happened to every lead', 'Follow each account from lead to client, and see why the others dropped out.',
         ['Account pipeline', 'Reasons a lead was lost']),
        ('send', 'Talk to leads where they are', 'WhatsApp conversations inside the CRM, and campaigns by WhatsApp, email and Meta ads.',
         ['WhatsApp inbox', 'Campaigns']),
    ],
    'brokerage-platform': [
        ('web', 'List once, publish everywhere', 'One listing goes to Bayut, Property Finder and Dubizzle, and you see straight away if a portal refuses it.',
         ['One listing hub', 'Portal publishing', 'Status on every portal']),
        ('target', 'Spend where the leads come from', 'See how many leads each listing brought from each portal.',
         ['Leads by portal']),
        ('check', 'Deals that follow your rules', 'Every deal has its stage and goes through approval before it goes out, and offers go to clients from the system.',
         ['Deal pipeline', 'Digital sales offers']),
        ('coin', 'Commission without the spreadsheet', 'Commissions followed through to payment, with invoices, payments, bills and an accounting ledger.',
         ['Commission tracking', 'Finance']),
        ('users', 'Coach your agents', 'See what each agent did, and every meeting and task in one calendar.',
         ['Agent activity', 'Calendar and tasks']),
        ('phone', 'Reach clients on their phone', 'Campaigns by WhatsApp, email and Meta ads, and listings your agents can search on their phone.',
         ['Campaigns', 'Listings on mobile']),
    ],
    'property-management': [
        ('doc', 'Contracts without the paperwork', 'From the lease quotation to the approved contract, with Ejari details kept on each tenancy.',
         ['Lease quotations', 'Tenancy contracts', 'Ejari', 'Approvals']),
        ('cheque', 'Every cheque accounted for', 'Every post dated cheque recorded on its contract, and bounced cheques flagged.',
         ['Post dated cheques']),
        ('coin', 'Rent collected on schedule', 'Rent invoiced and collected against each contract, monthly, quarterly or as agreed.',
         ['Rent collection', 'Payment schedules']),
        ('renew', 'Renewals before the lease ends', 'Reminders before a lease runs out, so the renewal is agreed in good time.',
         ['Renewals']),
        ('tool', 'Repairs tracked to the end', 'Work orders for each unit, with who pays and who does the job.',
         ['Maintenance and cleaning']),
        ('key', 'Owners and tenants in the loop', 'Each owner’s agreement is kept with their units. Owners see payouts and statements, and tenants pay by card and report problems.',
         ['Management agreements', 'Owner app', 'Tenant app']),
    ],
    'developer-platform': [
        ('unit', 'One live inventory for everyone', 'Every unit in every project with its price, scheme and status, the same for your sales team and your brokers.',
         ['Unit inventory']),
        ('lock', 'No two brokers on one unit', 'Offers go to buyers directly or through a broker, and a reserved unit is held for everyone until its hold expires.',
         ['Sales offers', 'Reservations']),
        ('sign', 'From SPA to the last instalment', 'The SPA and Oqood are kept with each sale, with its instalment schedule and post dated cheques.',
         ['SPA and Oqood', 'Payment plans']),
        ('coin', 'Collections you can see', 'Collected, overdue and due in the next 30 days, for each project.',
         ['Collections']),
        ('check', 'Every step approved', 'Reservations, offers, sales and payments are approved, sent back or rejected.',
         ['Approvals']),
        ('users', 'Brokers paid correctly', 'Commission for the brokers who bring buyers, tracked for each sale.',
         ['Broker commissions']),
    ],
}

# Property Management: Project Inventory, described, not shown
PM_INV = [
    ('home', 'Occupancy', 'Who lives where, and which units are ready to let, on notice or not ready.'),
    ('coin', 'Collections', 'Who has paid, who is overdue by 30, 60 or 90 days, and which cheques bounced.'),
    ('renew', 'Renewals', 'Which leases end in the next 120 days, and which still have no decision.'),
    ('tool', 'Maintenance', 'Where repairs are open, which are urgent or late, and which wait for an owner.'),
]

# Ask Optima: run Optima CRM by talking to it (a headless CRM). The main selling point (Ali, 17 Dec 2026).
# Ali, 17 Dec: live today in all four parts, used inside Optima CRM; it answers and gives reports, creates and updates
# records, assigns and follows up, and always asks before it changes anything. It does not send messages to clients.
# Brokerage jobs are Ali's own list (create deals, create and publish listings, agent and inquiry reports). The jobs
# for the other parts follow the same idea from each part's live features (MAIN above): Ali to confirm each one.
AI_POINTS = [
    ('check', 'Asks before it acts', 'It tells you what it is about to change and waits for your yes.'),
    ('eye', 'Shows its sources', 'Every answer shows where it came from, so you can check it.'),
    ('users', 'Respects access', 'Each person only gets answers from the records they can see.'),
    ('link', 'Your choice of AI', 'Connect Claude or ChatGPT with your own key.'),
]
_ASKS = 'It does the work for you, and checks with you before it changes anything.'
AI_PART = {
    'brokerage-platform': dict(
        tab='Brokerages',
        h2='Create deals and publish listings <em>just by asking</em>',
        lead='Ask Optima is the AI assistant inside Optima CRM. Tell it in plain words to create a listing, publish it to the portals, open a deal or pull your agent and inquiry reports. ' + _ASKS,
        chip='Create deals and publish listings just by asking',
        do=[('web', 'Create a listing', 'Create a listing for the 2 bedroom in Dubai Marina at AED 2.4M.'),
            ('send', 'Publish a listing', 'Publish the Dubai Marina listing to Bayut, Property Finder and Dubizzle.'),
            ('check', 'Create a deal', 'Create a deal for Omar Khan on the Dubai Marina listing at AED 2.35M.'),
            ('route', 'Assign inquiries', 'Give the new Property Finder inquiries to Sara.')],
        report=[('users', 'Agent report', 'How did each agent do this month: leads, meetings and deals?'),
                ('chart', 'Inquiries report', 'How many inquiries came in this week from each portal, and how many are not contacted yet?')],
        chat=[('you', 'Publish the 2 bedroom in Dubai Marina to Bayut, Property Finder and Dubizzle.', 0),
              ('ai', 'I\u2019ll publish the Dubai Marina listing (2 bedroom, AED 2.4M) to Bayut, Property Finder and Dubizzle. Shall I go ahead?', 1),
              ('you', 'Yes.', 0),
              ('ai', 'Done. It has gone to all three portals, and each portal\u2019s status shows on the listing.', 0)],
        event=('chat', 'Ask Optima', 'Listing published to the portals', 'Asked in plain words')),
    'property-management': dict(
        tab='Property managers',
        h2='Contracts, cheques and repairs <em>just by asking</em>',
        lead='Ask Optima is the AI assistant inside Optima CRM. Tell it in plain words to create a tenancy contract, record the cheques, open a work order or show who owes rent. ' + _ASKS,
        chip='Contracts, cheques and repairs just by asking',
        do=[('doc', 'Create a tenancy contract', 'Create a tenancy contract for unit 1204: Fatima Ali, AED 95,000 a year in 4 cheques.'),
            ('cheque', 'Record cheques', 'Record the 4 post dated cheques on the unit 1204 contract.'),
            ('tool', 'Open a work order', 'Open a work order for unit 803: the AC is not cooling. Give it to the maintenance team.'),
            ('renew', 'Plan renewals', 'Set a renewal reminder for every lease that ends in the next 90 days.')],
        report=[('coin', 'Collections report', 'Who is late with rent this month, and how much is overdue in total?'),
                ('home', 'Occupancy report', 'Which units in Tower B are vacant, and which are ready to let?')],
        chat=[('you', 'Create a tenancy contract for unit 1204: Fatima Ali, AED 95,000 a year in 4 cheques.', 0),
              ('ai', 'I\u2019ll create the contract for unit 1204 with Fatima Ali as the tenant, AED 95,000 a year in 4 cheques, and send it for approval. Shall I go ahead?', 1),
              ('you', 'Yes.', 0),
              ('ai', 'Done. The contract for unit 1204 is waiting for approval.', 0)],
        event=('chat', 'Ask Optima', 'Tenancy contract created', 'Asked in plain words')),
    'developer-platform': dict(
        tab='Developers',
        h2='Offers, reservations and collections <em>just by asking</em>',
        lead='Ask Optima is the AI assistant inside Optima CRM. Tell it in plain words to make a sales offer, reserve a unit, or show what is still available and what has been collected. ' + _ASKS,
        chip='Offers and reservations just by asking',
        do=[('doc', 'Create a sales offer', 'Create a sales offer for unit 1507 in Tower A for Omar Khan, with the 60/40 payment plan.'),
            ('lock', 'Reserve a unit', 'Reserve unit 1507 for Omar Khan and send it for approval.'),
            ('bell', 'Follow up', 'Remind me to call the broker about unit 1507 on Thursday.')],
        report=[('unit', 'Inventory report', 'How many units are still available in Tower A, by type?'),
                ('coin', 'Collections report', 'What did we collect this month, what is overdue and what is due in the next 30 days?'),
                ('users', 'Commission report', 'Which broker commissions are due, and for which sales?')],
        chat=[('you', 'Reserve unit 1507 in Tower A for Omar Khan.', 0),
              ('ai', 'Unit 1507 is available. I\u2019ll reserve it for Omar Khan and send the reservation for approval. Shall I go ahead?', 1),
              ('you', 'Yes.', 0),
              ('ai', 'Done. Unit 1507 is held for Omar Khan while the reservation waits for approval.', 0)],
        event=('chat', 'Ask Optima', 'Unit reserved, sent for approval', 'Asked in plain words')),
    'lead-management': dict(
        tab='Lead Management',
        h2='Leads assigned and followed up <em>just by asking</em>',
        lead='Ask Optima is the AI assistant inside Optima CRM. Tell it in plain words to add a lead, share out today\u2019s leads, set the follow ups or show who has not been called. ' + _ASKS,
        chip='Leads assigned and followed up just by asking',
        do=[('lead', 'Add a lead', 'Add a lead: Omar Khan, looking for a 2 bedroom in JVC, budget AED 1.5M.'),
            ('route', 'Assign leads', 'Give today\u2019s new website leads to Sara.'),
            ('bell', 'Set follow ups', 'Remind Sara to call each of them before 5 pm.')],
        report=[('clock', 'Contact report', 'Which leads have not been contacted in 7 days?'),
                ('users', 'Agent report', 'How many leads did each agent get this week, and how many have they contacted?'),
                ('funnel', 'Source report', 'Which source brought the most leads this month?')],
        chat=[('you', 'Give today\u2019s new website leads to Sara, and remind her to call each one before 5 pm.', 0),
              ('ai', 'I found 3 new website leads from today. I\u2019ll assign them to Sara and add a call reminder for 5:00 pm. Shall I go ahead?', 1),
              ('you', 'Yes, go ahead.', 0),
              ('ai', 'Done. 3 leads assigned to Sara, with reminders for 5:00 pm.', 0)],
        event=('chat', 'Ask Optima', '3 leads assigned to Sara', 'Asked in plain words')),
}
# Home (Ali, 17 Dec 2026): one generic section, no tabs, and the hero is about Ask Optima. The four kinds of business
# are shown once, by the doors further down, not again in the hero.
_BR, _PM, _DV, _LM = AI_PART['brokerage-platform'], AI_PART['property-management'], AI_PART['developer-platform'], AI_PART['lead-management']
AI_HOME = dict(
    eb='Real estate CRM for the UAE and the GCC',
    # Ali, 17 Dec: asked about "voice command" or "speak". Not used until voice input is confirmed live; "ask" covers
    # typing today and voice later. If voice goes live: h1 'Say it. <em>Optima CRM does it.</em>' and "Speak or type" in hero.
    h1='Just ask.<br> <em>Optima&nbsp;CRM<br> does the work.</em>',
    # Ali, 17 Dec: not one CRM for all; each platform is built for its own business. Generic, not a list of actions.
    hero='A CRM built for your kind of real estate business, whether you broker deals, manage buildings or develop projects. Tell it what you need in your own words and consider it done, like a colleague who knows your business and never goes home.',
    # Ali, 17 Dec: the home page is generic, not platform based; each platform's detail is on its own page.
    cards=[('chat', 'Ask Optima', 'New lead added and assigned', 'Asked in plain words'),
           ('chat', 'Ask Optima', 'Follow up set for Thursday', 'Done after you said yes'),
           ('chat', 'Ask Optima', 'Monthly report ready', 'From your own records'),
           ('chat', 'Ask Optima', 'Overdue tasks listed', 'With the records they came from')],
    h2='It works the way <em>your business works</em>',
    lead='Ask Optima is built into every Optima CRM platform and works with your own records, whatever kind of real estate business you run. Type what you need, and it checks with you before it changes anything.',
    do=[('pen', 'Create and update records', 'Add a new client: Omar Khan, budget AED 1.5M.'),
        ('route', 'Hand out the work', 'Give today\u2019s new leads to Sara.'),
        ('bell', 'Set follow ups', 'Remind me to call Omar on Thursday at 10.'),
        ('arrow', 'Move things forward', 'Move Omar\u2019s file to the next stage.')],
    report=[('clock', 'What is overdue', 'Which of my tasks are overdue?'),
            ('users', 'How the team is doing', 'How did each agent do this month?')],
    chat=_LM['chat'])
AI_FAQ_Q = 'What can the AI in Optima CRM do?'
AI_FAQ = ('<details><summary>%s</summary><p>Ask Optima is the AI assistant built into every Optima CRM platform. Type what you '
          'need in plain words and it does the work with your own records: it creates and updates records, hands out leads and '
          'tasks, moves work to the next stage, sets follow ups and gives you reports. It tells you what it is about to change '
          'and waits for your yes. Every answer shows the records it came from, each person only gets answers from the records '
          'they can see, and you connect Claude or ChatGPT with your own key.</p></details>' % AI_FAQ_Q)
# Home questions: generic ones only (Ali, 17 Dec). Platform questions stay on the platform pages.
HOME_FAQ = ['Which portals and lead sources does Optima CRM connect to?', AI_FAQ_Q, 'How are leads assigned to agents?',
            'Can managers see what each agent is doing?', 'Can we start with one part and add more later?',
            'Can you move our data from spreadsheets?', 'Does it work on mobile?', 'Who owns our data?',
            'Do you serve real estate companies outside the UAE?', 'How is it priced?']
AI_PAGES = ['home', 'lead-management', 'brokerage-platform', 'property-management', 'developer-platform']
