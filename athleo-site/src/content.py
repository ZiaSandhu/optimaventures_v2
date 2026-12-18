"""Every word on the Athleo site, in one place.

Sources, and nothing else (Ali, 17 Dec 2026: "don't misinform the portfolio"):
  - the approved Athleo page on optimaventures.ae (src/parts/40_athleo.html in this repo)
  - goathleo.com (the old product site), read on 17 Dec 2026
  - Ali's answers on 17 Dec 2026:
      AI Assistant: live; answers questions and gives reports, creates and updates records, sends broadcasts and
      reminders, writes development reviews for coaches; used by owners and managers (web console) and coaches
      (coach app); always asks before it changes or sends anything.
      Court booking, promotions, MVP awards and white label are all live.
      No app screens anywhere (as for Optima CRM). WhatsApp +971 50 875 0960.
Rules: plain English, no dashes as connectors, no numbers or results we cannot back up, no faces in photos.
"""

WA = '971508750960'
WA_SHOW = '+971 50 875 0960'
EMAIL = 'info@optimaventures.ae'
PLAY = 'https://play.google.com/store/apps/details?id=com.optimageeks.academyPro'
PRIVACY = '#privacy-policy'  # our own legal pages, built from ../../legal/legal.py
TERMS = '#terms'


# ---------- home ----------
HERO = dict(
    eb='Sports academy software for the UAE',
    h1='Just ask.<br> <em>Athleo does<br> the admin.</em>',
    lead='You get back to coaching. Athleo is the academy app for any sport, from football and swimming to padel and martial arts: enrollment, fees, schedules, attendance, player progress and tournaments in one place, with an AI Assistant built in.',
    # The hero reel: one sport at a time behind the words, each with one thing Athleo just did for it.
    # (sport, photo, how the photo zooms (transform origin), card icon, card label, card line, card note)
    reel=[('Football', 'hero-pitch-night', '60% 55%', 'coin', 'Fees', 'Monthly fee paid', 'By card or transfer slip'),
          ('Basketball', 'hero-basketball', '66% 70%', 'cast', 'Broadcast', 'Saturday moved to court 2', 'Every family told at once'),
          ('Swimming', 'hero-swimming', '70% 50%', 'check', 'Attendance', 'Marked at the poolside', 'Parents see it straight away'),
          ('Tennis', 'hero-tennis', '68% 48%', 'spark', 'AI Assistant', 'Fee reminders sent', 'After you said yes'),
          ('Padel', 'hero-padel', '66% 40%', 'court', 'Court booking', 'Court booked and paid', 'Online, with no app to download'),
          ('Athletics', 'hero-athletics', '75% 60%', 'spark', 'AI Assistant', 'Development review drafted', 'For the coach to check first'),
          ('Cricket', 'hero-cricket', '64% 60%', 'trophy', 'Tournament', 'Consent given', 'And the fee paid in the app')],
)

# Ali's list, 17 Dec 2026 (hockey from his earlier message). "motorcade" waits for Ali to confirm what he meant.
ALL_SPORTS = ['Football', 'Basketball', 'Tennis', 'Padel', 'Pickleball', 'Badminton', 'Swimming', 'Cricket', 'Baseball', 'Volleyball',
              'Rugby', 'Hockey', 'Athletics', 'Gymnastics', 'Martial arts', 'Karate']
SPORTS = dict(
    eb='Any sport',
    h2='Built for <em>the way you train</em>',
    lead='Squads by age group, classes by level, or courts rented by the hour: groups, sessions, venues and fees follow the way your sport runs.',
    # One photo card for every sport on Ali's list, in his order.
    tiles=[('Football', 'football-aerial-tile', 'Squads by age group, every pitch in one calendar.'),
           ('Basketball', 'basketball-hoop', 'Teams, court times and season stats for every player.'),
           ('Tennis', 'tennis-ball', 'Lessons on every court, and free hours booked online.'),
           ('Padel', 'padel-court', 'Courts booked and paid online, next to your coaching.'),
           ('Pickleball', 'pickleball-paddles', 'Group lessons, and courts rented out by the hour.'),
           ('Badminton', 'badminton-court-tile', 'Coaching on your courts, and spare hours rented out.'),
           ('Swimming', 'swimming-pool', 'Groups by level, with attendance marked poolside.'),
           ('Cricket', 'cricket-ball-tile', 'Nets and match days in one calendar.'),
           ('Baseball', 'baseball-balls', 'Teams by age, with practice and game days in one place.'),
           ('Volleyball', 'volleyball-sand', 'Squads, training times and tournament entries in the app.'),
           ('Rugby', 'rugby-posts', 'Age group squads, and parent consent for every tournament.'),
           ('Hockey', 'hockey-goal-tile', 'Training and match days, with attendance marked pitch side.'),
           ('Athletics', 'athletics-track', 'Training groups by age, and every athlete\u2019s progress.'),
           ('Gymnastics', 'gymnastics-rings', 'Classes by age and level, with progress parents can see.'),
           ('Martial arts', 'martial-arts-mats', 'Classes, progress reviews and MVP awards in one place.'),
           ('Karate', 'karate-belt', 'Classes by age and belt, with monthly fees paid in the app.')],
    more='Coach something else? We set Athleo up for it too. <a class="go" href="#contact">Tell us your sport</a>',
)

AI = dict(
    eb='AI Assistant \u00b7 built in',
    h2='Your assistant coach <em>for the admin</em>',
    lead='Athleo\u2019s AI Assistant works in the web console for owners and managers, and in the coach app for coaches. Tell it what you need in plain words: it finds the answer, updates the record, sends the message or writes the review.',
    hl='It tells you what it is about to change or send, and waits for your yes.',
    who=[('Owners and managers', 'In the web console'), ('Coaches', 'In the coach app')],
    do=[('pen', 'Add and update records', 'Add Adam to the under 10 group from next month.'),
        ('cast', 'Send a broadcast', 'Tell the under 12 families that Saturday moves to pitch 2.'),
        ('bell', 'Send fee reminders', 'Remind every family whose fee is still due this month.'),
        ('doc', 'Write a development review', 'Write Adam\u2019s development review for this term.')],
    report=[('coin', 'Fees', 'Who still owes this month, and how much in total?'),
            ('check', 'Attendance', 'Which players missed the last two sessions?')],
    chat=[('you', 'Tell the under 12 families that Saturday\u2019s session moves to pitch 2.', 0),
          ('ai', 'I\u2019ll send a venue change broadcast to every family in the under 12 group: Saturday\u2019s session moves to pitch 2. Shall I send it?', 1),
          ('you', 'Yes, send it.', 0),
          ('ai', 'Sent. Every family in the under 12 group has it in their app.', 0)],
    points=[('check', 'Asks before it acts', 'Nothing is changed or sent until you say yes.'),
            ('users', 'Works within each role', 'People only see what their role allows.'),
            ('lock', 'Your academy only', 'Each academy\u2019s data is kept separate.'),
            ('pin', 'Hosted in the UAE', 'Your academy\u2019s records are kept on servers in the UAE, and they belong to you.')],
)

# the drag comparison: the words are the approved ones from the company site
FAMILIAR = dict(
    eb='Sound familiar?',
    h2='Group chats, paper registers <em>and fees on a spreadsheet?</em>',
    lead='Drag the handle to see the same week with Athleo.',
    before=['Is training on today?', 'Which court are we on?', 'Sorry, I will send the fee tomorrow', 'Was my son at training on Tuesday?'],
    after=[('coin', 'Fees', 'Paid by card or slip'), ('cal', 'Saturday', 'Moved to pitch 2, everyone told'), ('check', 'Attendance', 'Marked, parents see it'), ('trophy', 'Tournament', 'Consent and fee in the app')],
    pairs=[('Families ask in group chats if training is on.', 'Every session, venue and court is in the app.'),
           ('Fees are chased one parent at a time.', 'Fees are created every month, and parents who owe get a reminder.'),
           ('Transfer screenshots arrive on different phones.', 'Parents pay by card or upload the slip, and you approve it.'),
           ('Attendance is kept on paper.', 'Coaches mark it on their phone, and parents see it straight away.'),
           ('Tournament consent and fees come on paper and in cash.', 'Parents give consent and pay in the app.'),
           ('Court bookings come by phone.', 'Customers book and pay online.')],
)

# a month at the academy, hand to hand
MONTH = dict(
    eb='Hand to hand',
    h2='One month at the academy, <em>without the chasing</em>',
    lead='Follow one player through a month. Press a moment to jump to it.',
    steps=[('Parent', 'lead', 'Family joins', 'The parent enrolls their child from your link, on their phone, and you approve the request.'),
           ('Athleo', 'coin', 'Fee created', 'This month\u2019s fee is created for every player, and parents with a fee due get a reminder.'),
           ('Parent', 'card', 'Fee paid', 'By card in the app, or with a transfer slip that you approve.'),
           ('Owner and AI Assistant', 'cast', 'Plans change', 'You ask the AI Assistant to tell the group about the new pitch. It checks with you, then every family has it.'),
           ('Coach', 'check', 'Attendance marked', 'Present, late, absent or excused, from the side of the pitch. Parents see it straight away.'),
           ('Coach and AI Assistant', 'doc', 'Review written', 'The coach asks the AI Assistant for the term\u2019s development review, reads it, and the family sees the progress.'),
           ('Parent and player', 'trophy', 'Tournament day', 'Consent given and the fee paid in the app, and the fixture is on the player\u2019s phone.')],
)

BENEFITS = dict(
    eb='What Athleo does for you',
    h2='Everything your academy runs on, <em>in one app</em>',
    lead='The main parts, and what they change for your team. The full tour comes with your demo.',
    cards=[('lead', 'Families join with one link', 'Parents enroll their child from your branded link, and you approve each request.', ['Enrollment requests']),
           ('coin', 'Fees without the chasing', 'Fees are created every month, parents who owe get a reminder, and they pay by card or slip.', ['Monthly fees', 'Reminders', 'Sibling discounts']),
           ('cal', 'One calendar, one message', 'Every session with its group, venue, court and coach, and one broadcast when plans change.', ['Session calendar', 'Broadcasts']),
           ('check', 'Attendance from the pitch side', 'Coaches mark it from today\u2019s session, and parents see it straight away.', ['Attendance rate', 'Streaks']),
           ('chart', 'Every player\u2019s progress', 'Development reviews, session stats and season totals that players and parents can see.', ['Development reviews', 'Stats']),
           ('star', 'MVP awards', 'Appreciations and MVP awards that celebrate players and keep families involved.', ['Appreciations', 'MVP awards']),
           ('trophy', 'Tournaments without the paperwork', 'Squads by age group, fixtures and results, with parent consent and fees in the app.', ['Rosters', 'Consent', 'Results']),
           ('court', 'Courts rented by the hour', 'Customers book and pay for your free hours online, with no app to download.', ['Booking page', 'Card payment']),
           ('target', 'Promotions that fill sessions', 'Offers and campaigns that fill sessions and bring in new families.', ['Promotions'])],
)

ROLES = dict(
    eb='One app, five roles',
    h2='Everyone sees <em>what they need</em>',
    lead='Owners, managers, coaches, parents and players each have their own view, on their phone or at their desk.',
    cards=[('key', 'Owners and directors', 'Players, coaches, today\u2019s sessions and the month\u2019s fees at a glance. Approve new families and send broadcasts.'),
           ('branch', 'Managers', 'The day to day running of their branch, with access set by their role.'),
           ('whistle', 'Coaches', 'Today\u2019s sessions, attendance, stats and development reviews, from the side of the pitch.'),
           ('users', 'Parents and families', 'All their children in one place, with fees, sessions, tournaments and messages from the academy.'),
           ('ball', 'Players', 'Their sessions, next match, stats and attendance streak.')],
)

APPS = dict(
    eb='Web and mobile',
    h2='A console for the office, <em>apps for the pitch</em>',
    lead='Everything stays in step between the office, the coaches and the families.',
    cards=[('web', 'Web console', 'Any browser', 'Enrollment, fees, rosters, schedules and messages for owners and managers.'),
           ('phone', 'Coach app', 'iPhone and Android', 'Attendance, schedules, development reviews and squad broadcasts.'),
           ('home', 'Parent app', 'iPhone and Android', 'Payments, updates and each child\u2019s progress.')],
    trust=[('pin', 'Hosted in the UAE'), ('lock', 'Your data belongs to you'), ('users', 'Each academy kept separate'), ('brand', 'Your academy\u2019s colours and brand')],
)

STEPS = dict(
    eb='Getting started',
    h2='Set up with you <em>by our Dubai team</em>',
    steps=[('Walkthrough', 'Your academy, then a quote in AED.'),
           ('Setup', 'Players, groups, schedules and fees set up for you.'),
           ('Training', 'Coaches and the office ready before families join.'),
           ('Go live', 'Families invited, with our Dubai team on call.')],
)

FAQ = [
    ('What does Athleo do?', 'Athleo runs the day to day of a sports academy: enrollment, monthly fees, schedules, broadcasts, attendance, player progress, tournaments, court booking and promotions, with one app for owners, managers, coaches, parents and players.'),
    ('Which sports does Athleo work for?', 'Football, basketball, tennis, padel, pickleball, badminton, swimming, cricket, baseball, volleyball, rugby, hockey, athletics, gymnastics, martial arts and karate, and any other sport you coach. Groups and sessions are set up the way your academy trains.'),
    ('What can the AI Assistant do?', 'Owners and managers use it in the web console, and coaches in the coach app. It answers questions and gives reports, adds and updates records, sends broadcasts and fee reminders, and writes development reviews for coaches. It tells you what it is about to change or send, and waits for your yes.'),
    ('How do parents pay?', 'By card in the app, or by uploading a transfer slip that you approve.'),
    ('Do families with more than one child get one view?', 'Yes. Parents see all their children in one place, and you can give a sibling discount.'),
    ('How do coaches mark attendance?', 'From today\u2019s session in the app: present, late, absent or excused for each player, or the whole group at once. Parents see it straight away.'),
    ('Can we send urgent messages to every family?', 'Yes. Broadcasts go to every family at once, with types for cancellations, venue changes and safety alerts, and there is an emergency broadcast button on the dashboard.'),
    ('Can we run more than one branch?', 'Yes. You can work in one branch or see all of them together, with access set by role.'),
    ('Can the app carry our academy\u2019s brand?', 'Yes. Athleo is white label: your academy\u2019s colours and identity are on every screen families see.'),
    ('Can we rent out our courts?', 'Yes. With court booking, customers book and pay for your free hours online, without downloading the app.'),
    ('Where is our data kept?', 'Athleo is hosted in the UAE. Your data belongs to you, each academy\u2019s data is kept separate, and people only see what their role allows. Requests to the AI Assistant are worked out by OpenAI and Anthropic. Our Privacy Policy has the details.'),
    ('Which devices does it run on?', 'iPhone, Android and the web: apps for coaches, parents and players, and a web console for the office.'),
    ('Do you set it up for us?', 'Yes. Our Dubai team imports your players, sets up your groups and fees, and shows your coaches how it works before you go live.'),
    ('How is it priced?', 'It depends on which parts you use and the size of your academy. Book a demo and we will send you a quote in AED.'),
]

CTA = dict(h2='See Athleo with <em>your own academy</em>', p='A short walkthrough built around your sports, groups and fees, then a quote in AED.')

# ---------- features page (the detail) ----------
FEATURES_HERO = dict(eb='Inside Athleo', h1='Everything your academy <em>runs on, in detail</em>',
                     lead='Every part of Athleo, what it does and what it includes. Jump to yours.')
# Every part shows a drawing (feature_art.py), four short points, and an "Everything in ..." panel.
# seo: paragraphs for search engines. They sit in that panel, which opens on a click and is read by Google.
# Add plain sentences, for example: seo=['Athleo handles monthly fees for sports academies in Dubai ...'].
AREAS = [
    dict(id='fees', tab='Fees', icon='coin', eb='Enrollment and fees', h2='Monthly fees <em>without the chasing</em>',
         lead='Families join with one link, get monthly fee reminders and pay by card or transfer slip.',
         pts=[('card', 'Card or transfer slip'), ('bell', 'Reminders sent for you'), ('users', 'Sibling discounts'), ('chart', 'Paid, pending and overdue')],
         seo=[],
         flow=[('Family joins', 'With your link, approved by you'), ('Fee created', 'Every month, for each player'), ('Reminder', 'Sent to parents with a fee due'),
               ('Payment', 'By card, or a transfer slip in the app'), ('Approved', 'You approve or reject the slip'), ('Up to date', 'Collected, outstanding and collection rate')],
         inc=[('Enrollment requests', 'New families apply from your branded link, and you approve them.'), ('Monthly fees', 'Created every month for each player.'),
              ('Fee reminders', 'Sent to parents with fees due.'), ('Card payments', 'Parents pay by card in the app.'), ('Transfer slips', 'Parents upload the slip, and you approve or reject it.'),
              ('Sibling discounts', 'A discount for brothers and sisters.'), ('Paid, pending and overdue', 'Every fee by status, for any month.'), ('Parent view', 'What each family owes, and their payment history.')]),
    dict(id='schedules', tab='Schedules', icon='cal', eb='Schedules and broadcasts', h2='One calendar, <em>one message to everyone</em>',
         lead='Every session in one calendar, and one message to every family when plans change.',
         pts=[('cal', 'Month, week, day or list'), ('pin', 'Venues and courts'), ('doc', 'Ready message templates'), ('cast', 'Emergency broadcast')],
         seo=[],
         flow=[('Session planned', 'Group, venue, court and time'), ('In everyone\u2019s app', 'Parents and players see the schedule'), ('Plans change', 'A session is cancelled or moved'),
               ('Broadcast', 'Cancellation, venue change or safety alert'), ('Everyone told', 'Every family in the group, at once')],
         inc=[('Session calendar', 'By month, week, day or as a list.'), ('Groups', 'Sessions for each group, such as boys under 12.'), ('Venues and courts', 'Every session shows where it takes place.'),
              ('Coaches', 'Each session shows its coach.'), ('Kinds of broadcast', 'General, cancellation, venue change and safety alert.'), ('Templates', 'Ready messages for the updates you send most.'),
              ('Emergency broadcast', 'One button on the dashboard.'), ('Branches', 'Sessions for one branch or all of them.')]),
    dict(id='attendance', tab='Attendance', icon='check', eb='Attendance', h2='Attendance marked <em>from the side of the pitch</em>',
         lead='Coaches mark attendance from today\u2019s session, and parents see it straight away.',
         pts=[('check', 'Four statuses'), ('users', 'Mark the whole group'), ('phone', 'Parents see it straight away'), ('star', 'Rates and streaks')],
         seo=[],
         flow=[('Session starts', 'Today\u2019s sessions on the coach\u2019s phone'), ('Coach marks', 'Present, late, absent or excused'), ('Parents see it', 'Straight away, in the app'),
               ('Streaks update', 'Each player\u2019s rate and streak'), ('You see trends', 'Attendance across the academy')],
         inc=[('Four statuses', 'Present, late, absent or excused.'), ('Mark all', 'Mark the whole group at once, then change the few who differ.'), ('The coach\u2019s day', 'Today\u2019s sessions, groups and players on the coach\u2019s phone.'),
              ('Parent view', 'Every session their child attended or missed.'), ('Attendance rate', 'For every player, with present, absent and late counts.'), ('Streaks', 'How many sessions in a row each player has attended.'),
              ('Academy trends', 'Attendance across the academy.'), ('Stats from the session', 'Coaches open stats from the same session card.')]),
    dict(id='progress', tab='Progress', icon='chart', eb='Progress, reviews and MVP awards', h2='Every player\u2019s progress, <em>in one place</em>',
         lead='Coach ratings, session stats and season totals, with appreciations and MVP awards that families can see.',
         pts=[('pen', 'Development reviews'), ('chart', 'Season totals'), ('star', 'MVP awards'), ('spark', 'Appreciations')],
         seo=[],
         flow=[('Session', 'The coach records stats'), ('Report cycle', 'The coach writes a development review'), ('Stats', 'Season totals and per game averages'),
               ('Recognition', 'Appreciations and MVP awards'), ('Next match', 'In the player\u2019s app')],
         inc=[('Development reviews', 'Coaches rate each player for the report cycle.'), ('Session stats', 'Recorded by the coach from the session.'), ('Season totals', 'Or switch to per game averages.'),
              ('Appreciations', 'Celebrate a player\u2019s effort and progress.'), ('MVP awards', 'Recognition that families can see.'), ('Attendance and streaks', 'Every player\u2019s rate and run of sessions.'),
              ('Player home', 'Next match, streak and progress when they open the app.'), ('Parent view', 'Each child\u2019s sessions and progress in one place.')]),
    dict(id='tournaments', tab='Tournaments', icon='trophy', eb='Tournaments', h2='Consent and payment, <em>in the app</em>',
         lead='Categories, rosters, fees, fixtures and results, with parent consent and payment in the app.',
         pts=[('users', 'Categories and rosters'), ('check', 'Parent consent'), ('coin', 'Fees paid in the app'), ('trophy', 'Fixtures and results')],
         seo=[],
         flow=[('Create', 'Dates, venue and sport'), ('Categories and rosters', 'Squads by age group'), ('Consent and fees', 'Parents say yes and pay in the app'),
               ('Fixtures', 'Opponent, time and venue for every match'), ('Results', 'Recorded as the tournament runs')],
         inc=[('All your tournaments', 'Upcoming and completed, with past ones archived.'), ('Categories', 'Squads by age group.'), ('Rosters', 'Who is playing in each squad.'),
              ('Parent consent', 'Given in the app, so you see who has said yes.'), ('Tournament fees', 'Paid in the app.'), ('Fixtures', 'Opponent, time and venue for every match.'),
              ('Results', 'Recorded as the tournament runs.'), ('A guide built in', 'Step by step help for setting up a tournament.')]),
    dict(id='courts', tab='Courts', icon='court', eb='Court booking', h2='Rent the hours <em>you are not training</em>',
         lead='A booking page where customers pick a court and an hourly slot and pay by card, with no app to download.',
         pts=[('web', 'Booking page, no app'), ('court', 'Full or half court'), ('card', 'Card payment with VAT'), ('cal', 'One court calendar')],
         seo=[],
         flow=[('Booking page', 'Your own page, no app needed'), ('Choose', 'Venue, court, full or half, and time'), ('Pay', 'By card, with VAT shown in the total'),
               ('In your calendar', 'Next to your training sessions'), ('Change of plan', 'Free cancellation until your cut off, refunded to the card')],
         inc=[('Your booking page', 'Customers book on the web, with no app.'), ('Venues', 'Customers choose the venue.'), ('Full or half court', 'And which court.'),
              ('Hourly slots', 'One or several in a row.'), ('Card payment', 'With VAT included in the total.'), ('Free cancellation', 'Until a cut off you set, refunded to the card.'),
              ('One court calendar', 'Training and bookings side by side.'), ('My bookings', 'Customers see the courts they have booked.')]),
    dict(id='promotions', tab='Promotions', icon='target', eb='Promotions', h2='Fill sessions, <em>bring in new families</em>',
         lead='Launch offers and campaigns that fill sessions and bring new families to your academy.',
         pts=[('target', 'Offers and campaigns'), ('link', 'One enrollment link'), ('users', 'Sibling discounts'), ('lead', 'You approve each family')],
         seo=[],
         flow=[],
         inc=[('Promotions', 'Offers and campaigns to fill sessions and drive enrollment.'), ('Enrollment link', 'New families apply with one branded link.'), ('Sibling discounts', 'A discount for brothers and sisters.')]),
    dict(id='academy', tab='Branches', icon='branch', eb='Branches, your brand and reports', h2='Run the whole academy <em>from one place</em>',
         lead='One branch or many, under your academy\u2019s own colours and identity.',
         pts=[('chart', 'Owner dashboard'), ('branch', 'One branch or many'), ('brand', 'Your colours, white label'), ('lock', 'Roles and audit log')],
         seo=[],
         flow=[],
         inc=[('Owner dashboard', 'Players, coaches, groups, today\u2019s sessions and this month\u2019s fees at a glance.'), ('Revenue overview', 'Collected against expected, month by month, with your collection rate.'),
              ('Branches', 'Work in one branch or see all of them together.'), ('Roles', 'Owners, managers, coaches, parents and players each see what they need.'),
              ('White label', 'Your academy\u2019s colours and identity on every screen families see.'), ('Emergency broadcast', 'One button on the dashboard to reach every family at once.'),
              ('Audit log', 'A record of who changed what, and when.'), ('Notifications', 'Parents, players and coaches are told in the app when something changes.')]),
]

# Optional text at the foot of the Features page, for search engines. Shown only when paras has something in it.
FEATURES_SEO = dict(h2='', paras=[])

# ---------- book a demo ----------
CONTACT = dict(eb='Book a demo', h1='See Athleo with <em>your own academy</em>',
               lead='Tell us about your academy and our Dubai team will set up a walkthrough around your sports, groups and fees.',
               next=[('We reply', 'A person from our Dubai team contacts you to agree a time.'), ('Your demo', 'A walkthrough built around your own academy.'), ('Your quote', 'In AED, for the parts you use and the size of your academy.')],
               pricing_h='How pricing works', pricing_p='Athleo is priced by the parts you use and the size of your academy. After your demo we send a quote in AED, with no obligation.',
               sports=ALL_SPORTS + ['Multi-sport', 'Other'],
               sizes=['Up to 50', '51 to 150', '151 to 500', 'More than 500'])

PAGES = {
    'home': dict(path='', name='Home', t='Athleo | Sports Academy Software for the UAE',
                 d='Run your sports academy with Athleo: enrollment, fees, schedules, attendance and tournaments, with an AI Assistant that does the admin when you ask.'),
    'features': dict(path='features/', name='Features', t='Athleo Features | Fees, Attendance, Tournaments',
                     d='Every part of Athleo in detail: fees, schedules and broadcasts, attendance, player progress, tournaments, court booking, promotions and branches.'),
    'contact': dict(path='book-a-demo/', name='Book a demo', t='Book a Demo of Athleo | Pricing in AED',
                    d='Book a demo of Athleo with our team in Dubai and get a quote in AED for your academy. WhatsApp +971 50 875 0960.'),
    # legal pages: the words are in ../../legal/legal.py, shared with optimaventures.ae and Optima CRM
    'privacy-policy': dict(path='privacy-policy/', name='Privacy Policy', og='home', t='Privacy Policy | Athleo',
                           d='How Athleo collects, uses and protects information on this website and in the web console, the coach app and the parent app.'),
    'terms': dict(path='terms/', name='Terms and Conditions', og='home', t='Terms and Conditions | Athleo',
                  d='The terms for academies that use Athleo, for the coaches, parents and players they invite, and for this website.'),
    'delete-account': dict(path='delete-account/', name='Delete your account', og='home', t='Delete your Athleo account | Athleo',
                           d='How to ask for your Athleo account, or your child\u2019s information, to be deleted from the Ath-leo app, the coach and parent apps and the web console.'),
}
