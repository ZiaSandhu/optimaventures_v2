"""Legal pages for the three websites: optimaventures.ae, Optima CRM and Athleo.

The company details, your rights, cookies and contact are word for word the same on every site.
Each site's build imports this file and turns a document into a page with render().
There are three identical copies, one per project:
  optimaventures_v2/legal/legal.py, optima-crm-website/src/legal.py, athleo-website/src/legal.py
When you change one, copy it over the other two and rebuild the three sites.

What the pages rest on (17 Dec 2026):
- Optima CRM's current policy and terms at me.optima-crm.com/en/privacy and /en/terms (OVH Cloud hosting, B2B, Dubai courts,
  liability capped at 12 months of fees, no refunds unless the law requires).
- The Ath-leo app's policy at optimageeks.com/ath-leo/privacy-policy/ and its Google Play listing (published by OptimaGeeks LLC).
- What the three websites really do: no cookies or tracking scripts of their own, demo requests go from our server into
  our own Optima CRM, the server keeps the sender's IP address in memory only to stop abuse, Cloudflare in front.
- Ali's answers on 17 Dec 2026: OptimaVentures provides Athleo, OptimaGeeks LLC publishes the app; Athleo data is hosted
  in the UAE; card payments are described in general terms; Athleo's AI Assistant uses OpenAI and Anthropic.
- The UAE personal data protection law: Federal Decree-Law No. 45 of 2021.
These pages were written without a lawyer. Have them reviewed by a UAE lawyer before relying on them.
"""
from html import escape as E

UPDATED = '17 December 2026'
CO = 'OptimaVentures Consultancy FZCO'
ADDR = 'Dubai Silicon Oasis, Dubai, United Arab Emirates'
EMAIL = 'info@optimaventures.ae'
WA = '971508750960'
WA_SHOW = '+971 50 875 0960'
CRM_URL = 'https://me.optima-crm.com'
ATH_URL = 'https://goathleo.com'
CO_URL = 'https://optimaventures.ae'

def mail(subject=''):
    return '<a href="mailto:%s%s">%s</a>' % (EMAIL, ('?subject=' + subject.replace(' ', '%20')) if subject else '', EMAIL)

WA_LINK = '<a href="https://wa.me/%s" target="_blank" rel="noopener">%s</a>' % (WA, WA_SHOW)

# ---------------------------------------------------------------- shared sections
def who(product_line):
    return [
        '%s is run by <b>%s</b> ("OptimaVentures", "we", "us"), a free zone company in %s. %s' % (product_line[0], CO, ADDR, product_line[1]),
        'OptimaVentures is part of the Optima group, with OptimaSys in Marbella, Spain, and OptimaGeeks in Lahore, Pakistan.',
    ]

def rights(extra=None):
    b = [
        'Under the UAE\'s personal data protection law (Federal Decree-Law No. 45 of 2021), and any other law that applies to you, you can ask us to:',
        ('ul', ['tell you what personal data we hold about you and how we use it;',
                'give you a copy of it, and where the law allows, in a form you can take to another service;',
                'correct data that is wrong or incomplete;',
                'delete your data when we no longer need it, or when the law gives you that right;',
                'stop or limit how we use it, for example for marketing;',
                'stop relying on your consent, where we asked for it. This does not undo what we did before.']),
        'To use any of these rights, write to %s or message us on WhatsApp at %s. We may ask you to confirm who you are first, so that we never give your data to someone else. We reply as soon as we can, and within 30 days.' % (mail('Privacy request'), WA_LINK),
        'If you are not happy with our answer, you can complain to the authority responsible for personal data protection in the UAE.',
    ]
    return b + (extra or [])

def cookies(app_line=None):
    b = [
        'This website does not use advertising or analytics cookies, and it does not follow you to other sites.',
        ('ul', ['The website itself sets no cookies and stores nothing on your device.',
                'The website is delivered and protected by Cloudflare. Cloudflare may set a small security cookie to tell people apart from automated traffic. It is strictly necessary, and it does not say who you are.',
                'Links to WhatsApp, Google Maps and Google Play take you to those services, which have their own cookie rules.']),
    ]
    if app_line: b.append(app_line)
    b.append('If we ever add cookies that are not strictly necessary, we will update this policy first and ask for your consent where the law requires it.')
    return b

def contact_block(subject):
    return [
        'Questions about this page, or a request about your data:',
        ('ul', ['Email: %s' % mail(subject), 'WhatsApp or phone: %s' % WA_LINK, 'Post: %s, %s' % (CO, ADDR)]),
    ]

def changes(kind='policy'):
    return ['We may update this %s from time to time. When we do, we change the date at the top of the page. If a change matters to customers, we tell them before it takes effect.' % kind]

def enquiry(fields, product):
    return [
        'When you book a demo or write to us through the form on this site, we collect your name, %s, your email address and your phone or WhatsApp number, and anything you add in the optional fields, such as %s.' % (fields[0], fields[1]),
        'We use these details only to reply to you, arrange your demo and prepare your quote. Your request goes from our server straight into our own Optima CRM, where our team in Dubai follows it up. %s' % product,
        'To stop the form being misused, our server keeps your IP address in its memory for a short time and then forgets it. It is not written to a file.',
        'If you message us on WhatsApp, the conversation is carried by WhatsApp (part of Meta) under its own terms and privacy policy. If you email us, our email provider carries the message.',
        'We do not add you to a mailing list and we do not sell your details. We may contact you about the demo you asked for and, if you become a customer, about your service.',
    ]

TEAM_ACCESS = ('People in our team, including the people who build and support our software at our group company OptimaGeeks in Lahore, Pakistan, '
               'look at personal data only when a task needs it, such as answering your support request or fixing a problem, and only under our instructions.')

# ---------------------------------------------------------------- optimaventures.ae
def company_privacy():
    return dict(key='privacy-policy', title='Privacy Policy', eb='Legal', updated=UPDATED,
        lead='How OptimaVentures uses the details you share with us through this website, by email or on WhatsApp.',
        summary=['We collect only what you send us to book a demo or ask a question.',
                 'We use it to reply, arrange your demo and prepare your quote. We never sell it.',
                 'This website sets no cookies and has no tracking.',
                 'Optima CRM and Athleo have their own privacy policies, linked below.'],
        sections=[
            ('who-we-are', 'Who we are', who(('This website, optimaventures.ae,', 'We make, set up and support Optima CRM for real estate companies and Athleo for sports academies.')) + [
                'This policy covers this website and the messages you send us. When you use one of our products, its own privacy policy applies too: the <a href="%s/privacy-policy/">Optima CRM Privacy Policy</a> and the <a href="%s/privacy-policy/">Athleo Privacy Policy</a>.' % (CRM_URL, ATH_URL)]),
            ('what-we-collect', 'What we collect and why', enquiry(('your company name', 'your type of business, your role, when you would like to start and your message'),
                'If you become a customer, we keep your business contact details to run your account, send invoices and give you support.') + [
                ('h3', 'From suppliers and other businesses'),
                'If you work with us as a supplier or contractor, we keep the business contact details we need to work together and to pay you.']),
            ('legal-basis', 'Why we are allowed to use it', [
                'We use personal data because you asked us to (for example, by sending the form), because we need it for a contract with you or your company, because the law requires it (for example, keeping invoices), or to keep our websites and services secure.']),
            ('sharing', 'Who we share it with', [
                'We do not sell personal data. We share it only with the services that help us run our business, and only what each one needs:',
                ('ul', ['OVH Cloud, which hosts our Optima CRM, where your request is kept;',
                        'Cloudflare, which delivers and protects this website;',
                        'our email provider, and WhatsApp when you choose to message us there;',
                        'our group company OptimaGeeks, as explained below;',
                        'professional advisers, such as accountants and lawyers, and public authorities when the law requires it.']),
                TEAM_ACCESS]),
            ('where', 'Where your data is kept', [
                'Our Optima CRM is hosted by OVH Cloud. Data in it may be stored or handled in more than one country, and Cloudflare delivers this website from its network around the world. Wherever data goes, we protect it the same way.']),
            ('how-long', 'How long we keep it', [
                'We keep your enquiry while we are talking with you about a demo or a quote. If you do not become a customer, we delete it or remove what identifies you once we no longer need it. You can ask us to delete it at any time.',
                'If you become a customer, we keep your business details while you are a customer, and records such as invoices for as long as UAE law requires.']),
            ('security', 'How we protect it', [
                'This website and our services use encrypted connections. Access to personal data is limited to the people who need it for their work. No system is perfectly secure, but we take reasonable care, and we will tell you without delay if a problem puts your data at risk.']),
            ('your-rights', 'Your rights', rights()),
            ('cookies', 'Cookies', cookies()),
            ('children', 'Children', ['This website is for businesses. We do not knowingly collect data from children through it.']),
            ('other-sites', 'Other websites', ['Links to other websites, including WhatsApp, Google Maps and Google Play, take you to services we do not run. Their own privacy policies apply.']),
            ('changes', 'Changes to this policy', changes()),
            ('contact', 'Contact us', contact_block('Privacy')),
        ])

def company_terms():
    return dict(key='terms', title='Terms and Conditions', eb='Legal', updated=UPDATED,
        lead='The rules for using optimaventures.ae. Our products have their own terms, linked below.',
        summary=['Use this website lawfully and do not try to harm it.',
                 'Information here is general. Your quote and your agreement set what you get.',
                 'Optima CRM and Athleo each have their own terms.',
                 'UAE law applies, and the courts of Dubai decide any dispute.'],
        sections=[
            ('about', 'About these terms', [
                'This website is run by <b>%s</b> ("OptimaVentures", "we", "us"), a free zone company in %s. By using it, you agree to these terms. If you do not agree, please do not use the website.' % (CO, ADDR)]),
            ('our-products', 'Our products have their own terms', [
                'Using Optima CRM or Athleo is covered by that product\'s own terms: the <a href="%s/terms/">Optima CRM Terms and Conditions</a> and the <a href="%s/terms/">Athleo Terms and Conditions</a>. If you have a signed agreement or an accepted quote with us, it applies too.' % (CRM_URL, ATH_URL)]),
            ('using', 'Using this website', [
                'You may use this website to learn about us and our products and to contact us. You must not:',
                ('ul', ['break the law, or help anyone else to, through this website;',
                        'try to get into parts of the website or our systems that are not open to you, or disrupt them;',
                        'send false or automated demo requests, or messages that are abusive or not wanted;',
                        'copy large parts of the website, or collect its content or details with automated tools.'])]),
            ('information', 'The information on this website', [
                'We keep the website accurate and up to date, but it is general information and not advice. Features, availability and the way we work can change. Prices are only ever given in a written quote, in AED.',
                'Asking for a demo does not create a contract. A contract exists only when we both agree to a quote or sign an agreement.']),
            ('ip', 'Names, content and logos', [
                'The content and design of this website, and the names and logos of OptimaVentures, Optima CRM and Athleo, belong to us or to the people who license them to us. You may not use them without our written permission.',
                'The logos of our clients belong to those clients. Photos are used under their licences.']),
            ('links', 'Links to other websites', ['Links to other websites, such as WhatsApp, Google Maps and Google Play, are for your convenience. We do not run those websites and we are not responsible for them.']),
            ('warranty', 'No promises about the website', ['The website is provided as it is and as available. We do not promise that it will always work, or that it will be free of errors.']),
            ('liability', 'Our liability', [
                'To the fullest extent UAE law allows, we are not liable for any indirect or consequential loss, or for loss of profit, business or data, that comes from using this website. Nothing in these terms limits any liability that cannot be limited under UAE law.']),
            ('privacy', 'Your privacy', ['Our <a href="#privacy-policy">Privacy Policy</a> explains how we use the details you share with us.']),
            ('law', 'Governing law and courts', ['These terms are governed by the laws of the United Arab Emirates. The courts of Dubai have exclusive jurisdiction over any dispute about them.']),
            ('changes', 'Changes to these terms', ['We may update these terms from time to time. When we do, we change the date at the top of the page.']),
            ('contact', 'Contact us', contact_block('Terms')),
        ])

# ---------------------------------------------------------------- Optima CRM
CRM_FIELDS = ('your company name', 'your type of business, your role, when you would like to start and your message')

def crm_privacy():
    return dict(key='privacy-policy', title='Privacy Policy', eb='Legal', updated=UPDATED,
        lead='How we collect, use and protect information on this website and in Optima CRM: the web app and the apps for agents, owners and tenants.',
        summary=['Optima CRM is for businesses. Each company decides what goes into its own Optima CRM, and we handle that data for them.',
                 'We use information to run the service, support you and keep it secure. We never sell it.',
                 'Ask Optima uses the AI service your company chooses, with your company\'s own key.',
                 'Optima CRM is hosted by OVH Cloud. This website sets no cookies and has no tracking.'],
        sections=[
            ('who-we-are', 'Who we are', who(('Optima CRM', 'We make, sell, set up and support it for real estate companies in the UAE, Saudi Arabia and the GCC.')) + [
                'This policy covers this website and the Optima CRM platform: the web app and the mobile apps for agents, owners and tenants (together, the "Platform"). It is written for business users and applies to every customer and every person they allow to use the Platform.']),
            ('roles', 'Who decides how data is used', [
                ('ul', ['<b>Website visitors and demo requests:</b> we decide, and this policy explains how.',
                        '<b>Customer accounts and billing:</b> we decide how we use the business contact and billing details of our customers and their users.',
                        '<b>Customer Data:</b> everything a company puts into its own Optima CRM, such as leads, clients, owners, tenants, listings, deals, contracts, cheques, payments, documents and notes, belongs to that company. The company decides how it is used and is responsible for it. We handle it only to provide the Platform, support it and keep it working, as the company instructs.']),
                'If your details are in Optima CRM because a company uses it (for example, you are a client of a brokerage or a tenant of a property manager), that company is in charge of your data. Please ask them first. We will help them answer you.']),
            ('what-we-collect', 'What we collect', [
                ('h3', 'On this website'),
                ] + enquiry(CRM_FIELDS, 'If you become a customer, the rest of this policy applies too.') + [
                ('h3', 'When you use the Platform'),
                ('ul', ['business contact details: name, company name, email address and phone number;',
                        'account details for each user: name, email, phone, role and sign in details;',
                        'billing and payment details for your subscription;',
                        'Customer Data that your company uploads or creates;',
                        'sign in and usage data, device and browser details, IP address and approximate location, and system logs.']),
                ('h3', 'In the mobile apps'),
                ('ul', ['device type and operating system;',
                        'app usage and performance logs;',
                        'push notification settings and the device token used to send them, if you turn notifications on.']),
                'The apps do not read your contacts, photos or other data on your device unless a feature you use needs it, such as attaching a photo to a maintenance request.']),
            ('how-we-use', 'How we use it', [
                ('ul', ['to provide, run and look after the Platform;',
                        'to manage accounts, subscriptions and billing;',
                        'to give support and answer your questions;',
                        'to send notices about the service, such as changes and planned maintenance;',
                        'to improve features and how the Platform works;',
                        'to keep the Platform secure and stop misuse.']),
                'We use personal data because a customer or user asked us to, because we need it for our contract, because the law requires it, or to keep the Platform secure.']),
            ('ask-optima', 'Ask Optima and AI', [
                'Ask Optima works with the AI service your company chooses and connects with its own key: Anthropic (Claude) or OpenAI (ChatGPT). When a user asks Ask Optima something, the request and the records needed to answer it are sent to that service, under your company\'s own account and that service\'s terms with your company.',
                'Ask Optima tells the user what it is about to change and waits for a yes before it changes anything. Each user gets answers only from the records they are allowed to see.']),
            ('connected', 'Services your company connects', [
                'Your company can connect Optima CRM to other services, such as property portals (Bayut, Property Finder and Dubizzle), Meta (Facebook and Instagram lead ads, WhatsApp campaigns and the Conversions API), Mailchimp for email campaigns, and email. When it does, data moves between Optima CRM and that service as your company sets it up, under that service\'s own terms.',
                'Card payments made in the apps, such as rent paid by a tenant, are handled by a card payment provider under its own security standards.']),
            ('sharing', 'Who we share it with', [
                'We do not sell personal data. We share it only with the services that help us run the Platform, and only what each one needs:',
                ('ul', ['OVH Cloud, which hosts the Platform;',
                        'Cloudflare, which delivers and protects our websites;',
                        'card payment providers and our other service vendors;',
                        'the AI service and other services your company connects, as explained above;',
                        'our group company OptimaGeeks, as explained below;',
                        'professional advisers, and public authorities when the law requires it.']),
                'Every service we use must protect personal data in a way that matches this policy.',
                TEAM_ACCESS]),
            ('where', 'Where your data is kept', [
                'The Platform is hosted on secure cloud servers run by OVH Cloud. Customer Data may be stored or handled in more than one data centre and may cross borders as part of running the service. Wherever data goes, we protect it with the same technical and organisational safeguards.']),
            ('how-long', 'How long we keep it', [
                'We keep information for as long as we need it to provide the Platform and to meet our legal and contract duties.',
                'When a subscription ends, your company can ask for an export of its Customer Data within a reasonable period. After that, we delete Customer Data, except what we must keep by law. Copies in our backups are removed as those backups expire.',
                'Demo requests are kept as explained in "What we collect" above.']),
            ('security', 'How we protect it', [
                'We use reasonable administrative, technical and organisational measures to protect information from being accessed, changed, shared or destroyed without permission. The Platform and our websites use encrypted connections.',
                'No system can be guaranteed to be completely secure, and you accept that risk. If a problem puts your data at risk, we will tell the customers affected without delay.']),
            ('your-rights', 'Your rights', rights([
                'If the data is Customer Data, we will pass your request to the company that controls it and help them answer you.',
                'If you live in another country, such as Saudi Arabia, you also have the rights its law gives you.'])),
            ('delete-account', 'Deleting your app account', ['To ask for your Optima CRM app account and its data to be deleted, see <a href="#delete-account">Delete your account</a>.']),
            ('cookies', 'Cookies', cookies('The Optima CRM web app uses cookies and similar technologies to keep you signed in and secure, to make its features work, and to understand how it is used so we can improve it. You can control cookies in your browser, but the web app may not work properly without them.')),
            ('children', 'Children', ['Optima CRM and this website are for businesses. We do not knowingly collect data from children through them.']),
            ('other-sites', 'Other websites', ['The Platform and this website may link to websites and services we do not run. Their own privacy policies apply.']),
            ('changes', 'Changes to this policy', changes()),
            ('contact', 'Contact us', contact_block('Optima CRM privacy')),
        ])

def crm_terms():
    return dict(key='terms', title='Terms and Conditions', eb='Legal', updated=UPDATED,
        lead='The terms for using Optima CRM, the web app and the apps for agents, owners and tenants, and this website.',
        summary=['Optima CRM is sold to businesses only, by OptimaVentures in Dubai.',
                 'Fees are paid in advance. You can cancel at any time, and access lasts until the end of the paid term.',
                 'Your company owns its data and can export it if the subscription ends.',
                 'UAE law applies, and the courts of Dubai decide any dispute.'],
        sections=[
            ('about', 'About these terms', [
                'These terms govern your access to and use of the Optima CRM software as a service platform, including the web app and the mobile apps (together, the "Platform"), and this website.',
                'The Platform is provided by <b>%s</b> ("OptimaVentures", "we", "us"), a free zone company in %s. OptimaVentures is the only contracting party for customers of the Platform.' % (CO, ADDR),
                'By using the Platform, you confirm that you are acting for a business or other organisation and that you agree to these terms. If you have a signed agreement or an accepted quote with us, it applies together with these terms, and it wins where the two differ.']),
            ('definitions', 'Words we use', [
                ('ul', ['<b>Customer:</b> the business that registers for or subscribes to the Platform.',
                        '<b>User:</b> anyone the Customer allows to use the Platform, including its staff and, in the owner and tenant apps, its owners and tenants.',
                        '<b>Subscription:</b> the paid or trial right to use the Platform for a set period.',
                        '<b>Customer Data:</b> all data put into the Platform by or for the Customer.'])]),
            ('business-use', 'For business use', [
                'The Platform is provided to businesses only. You confirm that:',
                ('ul', ['you are allowed to bind the Customer to these terms;',
                        'the Platform will be used only for lawful business purposes;',
                        'you will make sure every User follows these terms.'])]),
            ('service', 'What the Platform includes', [
                'Optima CRM is a cloud based system for managing customers, leads, listings, deals, tenancies, projects and sales. We may:',
                ('ul', ['update, change or improve features;',
                        'add new features;',
                        'offer features or pricing differently from one customer to another;',
                        'stop or replace features.']),
                'These changes will not materially reduce the core features of an active Subscription.']),
            ('accounts', 'Accounts and security', [
                'The Customer is responsible for keeping sign in details confidential, for everything done under its accounts, and for telling us quickly about any access it did not allow. We are not liable for losses caused by sign in details that were shared or stolen, unless we caused it through gross negligence.']),
            ('apps', 'The mobile apps', [
                'The Platform includes mobile apps provided by OptimaVentures. These terms apply to them, and their availability may depend on the app stores. Apple Inc. and Google LLC are not responsible for the Platform or its content. We do not promise that the apps will always be available or free of errors.']),
            ('ask-optima', 'Ask Optima', [
                'Ask Optima uses the AI service the Customer chooses (Anthropic or OpenAI) with the Customer\'s own key. The Customer is responsible for its account with that service, its costs and its terms.',
                'Ask Optima tells the User what it is about to change and waits for a yes before it changes anything. AI can make mistakes: check its answers before relying on them. The Customer is responsible for the changes its Users approve.']),
            ('connected', 'Connected services', [
                'The Platform can connect to services run by others, such as property portals, Meta (Facebook, Instagram and WhatsApp) and email. Those services have their own terms, and they can change or stop how they work. We are not responsible for them, for example when a portal refuses a listing.',
                'The Customer is responsible for having the right to contact the people it messages through the Platform, and for following the rules of each service it uses.']),
            ('billing', 'Subscriptions, billing and payments', [
                ('ul', ['Subscriptions renew on a recurring basis.',
                        'Fees are paid in advance and do not include taxes, which are added where they apply.',
                        'User limits, features and usage depend on the plan or quote.',
                        'We may offer pricing or features case by case.',
                        'If fees are not paid, we may suspend or end access.']),
                'We may offer free trials, with their own conditions. We tell you about price changes in advance, and they apply from the next renewal.']),
            ('cancellation', 'Cancellation and refunds', [
                'You may cancel your Subscription at any time. Access stays active until the end of the current paid term. Fees for unused or cancelled Subscriptions are not refunded, unless the law requires it.']),
            ('acceptable-use', 'Acceptable use', [
                'You must not use the Platform for:',
                ('ul', ['anything unlawful or fraudulent;',
                        'interfering with the security or working of the Platform;',
                        'copying, reverse engineering or reselling the Platform;',
                        'uploading harmful code or content you have no right to use.']),
                'We may suspend access if these rules are broken.']),
            ('ip', 'Intellectual property', [
                'Optima CRM is built on licensed core technology first developed by Optimasys Europe. OptimaVentures keeps its own codebase and develops, runs, markets and sells the Platform itself.',
                'All intellectual property rights in the Platform belong to OptimaVentures, Optimasys Europe or their licensors. The Customer gets a limited, non exclusive, non transferable right to use the Platform during its Subscription.']),
            ('customer-data', 'Customer Data', [
                'The Customer owns its Customer Data. It allows us to host, process and send Customer Data only to provide the Platform. The Customer is responsible for having a lawful basis for the personal data it puts into the Platform. Our <a href="#privacy-policy">Privacy Policy</a> explains how we handle data.']),
            ('termination', 'Suspension and termination', [
                'We may suspend or end access straight away if fees are not paid, if these terms are broken, or if there is a security or legal risk. When access ends, the Customer can ask for an export of its Customer Data within a reasonable period.']),
            ('warranty', 'No warranties', ['The Platform is provided as it is and as available. We do not promise that it will always work, or that it will be free of errors.']),
            ('liability', 'Limitation of liability', [
                'To the fullest extent UAE law allows, OptimaVentures is not liable for indirect or consequential losses. Our total liability is limited to the fees the Customer paid in the twelve (12) months before the claim.']),
            ('indemnity', 'Indemnity', ['The Customer agrees to protect OptimaVentures from claims caused by misuse of the Platform or by breaking these terms, and to cover the costs of those claims.']),
            ('website', 'Using this website', [
                'Information on this website is general and may change. Prices are given only in a written quote, in AED. Asking for a demo does not create a contract. You must not misuse the website, for example by sending false demo requests or trying to get into our systems.']),
            ('law', 'Governing law and courts', ['These terms are governed by the laws of the United Arab Emirates. The courts of Dubai, UAE, have exclusive jurisdiction over any dispute.']),
            ('changes', 'Changes to these terms', ['We may update these terms from time to time. When we do, we change the date at the top of the page and tell customers about important changes in advance. Using the Platform after a change means you accept it.']),
            ('contact', 'Contact us', contact_block('Optima CRM terms')),
        ])

def crm_delete():
    return dict(key='delete-account', title='Delete your account', eb='Optima CRM apps', updated=UPDATED, kind='delete',
        lead='How to ask for your Optima CRM account and its data to be deleted. This covers the Optima CRM web app and the Optima CRM apps for agents, owners and tenants on iPhone and Android.',
        sections=[
            ('how', 'How to ask', [
                'Your Optima CRM account was set up by the company you work with or rent from, such as a brokerage or a property manager. You can ask them or us.',
                ('steps', [('Ask your company', 'An admin at your company can close your account and remove your details straight away.'),
                           ('Or ask us', 'Email %s with the subject "Delete my Optima CRM account", from the email address on your account. Tell us your name, the company that set up your account and the phone number on it. You can also message us on WhatsApp at %s.' % (mail('Delete my Optima CRM account'), WA_LINK)),
                           ('We check and confirm', 'We confirm it is really you, tell the company that set up your account, and finish within 30 days. We write to you when it is done.')]),
                ('cta', [('Email us to delete my account', 'mailto:%s?subject=Delete%%20my%%20Optima%%20CRM%%20account' % EMAIL, 'pu'), ('Ask on WhatsApp', 'https://wa.me/%s' % WA, 'wa')])]),
            ('what', 'What is deleted and what is kept', [
                ('table', ['', 'What happens'], [
                    ['<b>Your account</b>', 'Your sign in, profile, contact details and app notification settings are deleted.'],
                    ['<b>Your device</b>', 'The device tokens used to send you notifications are deleted.'],
                    ['<b>Records about you in your company\'s Optima CRM</b>', 'Your tenancy, payments, listings or deals belong to the company that keeps them. We pass your request to them, and they decide what they must keep.'],
                    ['<b>Invoices and payment records</b>', 'Kept for as long as UAE law requires, then deleted.'],
                    ['<b>Backups</b>', 'Copies are removed as our backups expire.']]),
                'You can also ask us to delete only some of your data, such as a photo you uploaded, without closing your account.']),
            ('more', 'More about your data', ['Our <a href="#privacy-policy">Privacy Policy</a> explains what we collect, why and your rights.']),
        ])

# ---------------------------------------------------------------- Athleo
ATH_FIELDS = ('your academy\'s name', 'your sport, the number of players, your location and your message')

def athleo_privacy():
    return dict(key='privacy-policy', title='Privacy Policy', eb='Legal', updated=UPDATED,
        lead='How we collect, use and protect information on this website and in Athleo: the web admin, the admin, coach, parent and player apps, and the booking page.',
        summary=['Each academy decides what goes into its own Athleo, and we handle that data for the academy.',
                 'Athleo keeps academies\', parents\' and players\' records on servers in the UAE.',
                 'The AI Assistant sends requests to OpenAI and Anthropic to work out its answers, and only sees what the person asking is allowed to see.',
                 'We never sell personal data or use children\'s data for advertising. This website sets no cookies.'],
        sections=[
            ('who-we-are', 'Who we are', who(('Athleo', 'We sell, set up and support Athleo for sports academies.')) + [
                'Our group company <b>OptimaGeeks LLC</b> builds Athleo and publishes the Ath-leo app on Google Play for us.',
                'This policy covers this website and the Athleo platform: the web admin, the admin app, the coach app, the parent app, the player app, the academy shop and the court booking page (together, "Athleo").']),
            ('roles', 'Who decides how data is used', [
                ('ul', ['<b>Website visitors and demo requests:</b> we decide, and this policy explains how.',
                        '<b>Academy accounts and billing:</b> we decide how we use the business contact and billing details of the academies we work with.',
                        '<b>Academy Data:</b> everything an academy keeps in Athleo about its owners, managers, coaches, parents, players and customers belongs to that academy. The academy decides how it is used and is responsible for it. We handle it only to provide Athleo, support it and keep it working, as the academy instructs.']),
                'If your or your child\'s details are in Athleo because of an academy, that academy is in charge of the data. Please ask them first. We will help them answer you.']),
            ('what-we-collect', 'What we collect', [
                ('h3', 'On this website'),
                ] + enquiry(ATH_FIELDS, 'If your academy starts using Athleo, the rest of this policy applies too.') + [
                ('h3', 'In Athleo'),
                ('ul', ['<b>Accounts:</b> for owners, managers, coaches, parents or guardians, adult players, and players given access by their academy: name, email address, phone number, role and sign in details.',
                        '<b>Players:</b> name, date of birth, sport, group or team, profile photo, and what the academy or a parent adds, such as documents, medical notes and emergency contacts.',
                        '<b>Activity:</b> sessions and venues, attendance, absence notices, coach check ins, development reviews, skill assessments, session stats, appreciations and MVP awards, tournament entries, consent requests and answers, broadcasts and gallery photos.',
                        '<b>Fees, bookings and the shop:</b> fees due and paid, memberships, transfer receipts, invoices, court bookings and shop orders, including the name and contact details of the person who books or orders.',
                        '<b>Photos and files</b> you upload, such as a transfer receipt, a document or a spreadsheet of players to import.',
                        '<b>Devices:</b> device identifiers, the token used to send push notifications, app version and logs.']),
                'Medical notes are sensitive information. They are added only by the academy or a parent, and only the people the academy allows can see them.']),
            ('how-we-use', 'How we use it', [
                ('ul', ['to run Athleo for each academy: enrollment and onboarding, fees, schedules, attendance, progress, tournaments, court booking, the shop and broadcasts;',
                        'to show each person what their role allows: coaches see the groups they coach, parents see their own children, and academy owners and managers see their academy;',
                        'to send session reminders, fee reminders and academy broadcasts by push notification, sign in codes, reminders and invites by WhatsApp, and emails;',
                        'to give support, keep Athleo secure and improve it;',
                        'to send academies notices about the service and their invoices.']),
                'We use personal data because an academy or a user asked us to, because we need it for our contract with the academy, because the law requires it, or to keep Athleo secure.']),
            ('ai', 'The AI Assistant', [
                'The AI Assistant is in the web admin and the admin app. It answers questions from the academy\'s own records. To work out an answer, it sends the request and the records it needs to OpenAI or Anthropic, which act as our service providers. Their servers may be outside the UAE.',
                'It only sees what the person asking is allowed to see, and only their own academy\'s records.',
                'A user can also connect another AI app to Athleo through a personal connection. That app can then read the academy data the user\'s role allows. The user chooses that app, and its own terms and privacy policy apply to what it reads.']),
            ('payments', 'Payments', [
                'Card payments for fees, tournaments, court bookings and shop orders are handled by a card payment provider under its own security standards. Transfer receipts are kept so that the academy can approve or reject them.']),
            ('children', 'Children', [
                'Many academies coach children, so Athleo holds information about them. A child\'s details are added by a parent or guardian, or by the academy.',
                ('ul', ['The academy must have a parent\'s or guardian\'s permission before it adds a child\'s details, medical notes or photos.',
                        'A player under 18 can have their own login only if the academy gives it, with a parent\'s or guardian\'s agreement, and the parent controls it. Consent requests for photos, travel or medical matters go to the right guardian.',
                        'We never sell children\'s data, and we never use it for advertising.',
                        'Parents and guardians can ask the academy, or us, to see, correct or delete their child\'s information.'])]),
            ('sharing', 'Who we share it with', [
                'We do not sell personal data. Inside an academy, people see only what their role allows. Outside the academy, we share data only with the services that help us run Athleo, and only what each one needs:',
                ('ul', ['our hosting provider in the UAE;',
                        'Cloudflare, which delivers and protects our websites;',
                        'the card payment provider;',
                        'OpenAI and Anthropic, for the AI Assistant;',
                        'Apple and Google, which deliver push notifications to phones;',
                        'the WhatsApp and email services that deliver sign in codes, reminders, invites and emails;',
                        'other booking apps, when an academy chooses to keep its court calendar in step with them;',
                        'other AI apps, when a user connects them through a personal connection;',
                        'our group company OptimaGeeks, as explained below;',
                        'professional advisers, and public authorities when the law requires it.']),
                TEAM_ACCESS]),
            ('where', 'Where your data is kept', [
                'Academy Data in Athleo is stored on servers in the UAE. Requests to the AI Assistant are processed by OpenAI or Anthropic, whose servers may be outside the UAE.',
                'Demo requests from this website are kept in our own Optima CRM, which is hosted by OVH Cloud and may be stored outside the UAE. Wherever data goes, we protect it the same way.']),
            ('how-long', 'How long we keep it', [
                'We keep account and player information while the account, or the child\'s enrollment with the academy, is active. After that, records are archived and then deleted, or changed so that they no longer identify anyone, after the retention period the academy sets.',
                'Payment records are kept for as long as UAE law requires. When an academy stops using Athleo, it can ask for an export of its Academy Data within a reasonable period, after which we delete it. Copies in our backups are removed as those backups expire.',
                'Demo requests are kept as explained in "What we collect" above.']),
            ('security', 'How we protect it', [
                'Data is encrypted while it travels between your device and Athleo. Access is limited by role, so coaches, parents and staff see only what they need. No system is perfectly secure, but we take reasonable care, and we will tell the academies affected without delay if a problem puts data at risk.']),
            ('your-rights', 'Your rights', rights(['If the data is Academy Data, we will pass your request to the academy and help them answer you.'])),
            ('delete-account', 'Deleting your account', ['To ask for your Athleo account, or your child\'s information, to be deleted, see <a href="#delete-account">Delete your account</a>.']),
            ('cookies', 'Cookies', cookies('The web admin, the booking page and the apps keep you signed in and secure with what they need on your device. They do not use advertising cookies.')),
            ('other-sites', 'Other websites', ['Athleo and this website may link to websites and services we do not run. Their own privacy policies apply.']),
            ('changes', 'Changes to this policy', changes()),
            ('contact', 'Contact us', contact_block('Athleo privacy')),
        ])

def athleo_terms():
    return dict(key='terms', title='Terms and Conditions', eb='Legal', updated=UPDATED,
        lead='The terms for academies that use Athleo, for the people they invite, and for this website.',
        summary=['Academies subscribe to Athleo. Coaches, parents and players use it through their academy.',
                 'Academy fees, tournament fees, court bookings and shop orders are owed to the academy, which handles refunds.',
                 'The academy owns its data, and must have permission for children\'s details, medical notes and photos.',
                 'UAE law applies, and the courts of Dubai decide any dispute.'],
        sections=[
            ('about', 'About these terms', [
                'These terms govern Athleo: the web admin, the admin app, the coach app, the parent app, the player app, the academy shop and the court booking page (together, "Athleo"), and this website.',
                'Athleo is provided by <b>%s</b> ("OptimaVentures", "we", "us"), a free zone company in %s. Our group company OptimaGeeks LLC builds Athleo and publishes the Ath-leo app on Google Play for us. OptimaVentures is the only contracting party for academies.' % (CO, ADDR),
                'By using Athleo, you agree to these terms. If your academy has a signed agreement or an accepted quote with us, it applies together with these terms, and it wins where the two differ.']),
            ('definitions', 'Words we use', [
                ('ul', ['<b>Academy:</b> the sports academy or club that subscribes to Athleo.',
                        '<b>User:</b> anyone the Academy invites to use Athleo, such as its owners, managers, coaches, parents and players.',
                        '<b>Subscription:</b> the paid or trial right to use Athleo for a set period.',
                        '<b>Academy Data:</b> all data put into Athleo by or for the Academy and its Users.'])]),
            ('academies', 'For academies', [
                'Athleo is sold to academies as businesses. The person who signs up confirms that they may bind the Academy to these terms. The Academy:',
                ('ul', ['uses Athleo only for lawful purposes;',
                        'keeps its information accurate, including its fees and session times;',
                        'has a parent\'s or guardian\'s permission before it adds a child\'s details, medical notes or photos, and before it gives a player under 18 their own access;',
                        'makes sure its Users follow these terms.'])]),
            ('users', 'For coaches, parents and players', [
                'You get access through your academy. Use Athleo only for your academy\'s activities, keep your sign in details private, and add only information you have the right to share. Questions about sessions, fees or your child\'s records go to your academy first.']),
            ('service', 'What Athleo includes', [
                'Athleo helps academies run players and families, enrollment, fees, schedules, broadcasts, attendance, player progress, tournaments, court booking, an academy shop and promotions. We may:',
                ('ul', ['update, change or improve features;',
                        'add new features;',
                        'offer features or pricing differently from one academy to another;',
                        'stop or replace features.']),
                'These changes will not materially reduce the core features of an active Subscription.']),
            ('accounts', 'Accounts and security', [
                'The Academy is responsible for keeping sign in details confidential, for everything done under its accounts, and for telling us quickly about any access it did not allow. We are not liable for losses caused by sign in details that were shared or stolen, unless we caused it through gross negligence.']),
            ('apps', 'The apps', [
                'The Athleo apps are subject to these terms, and their availability may depend on the app stores. Apple Inc. and Google LLC are not responsible for Athleo or its content. We do not promise that the apps will always be available or free of errors.']),
            ('ai', 'The AI Assistant', [
                'The AI Assistant uses OpenAI and Anthropic to work out its answers from the Academy\'s records, and it only sees what the person asking is allowed to see. AI can make mistakes: check an answer before you act on it.',
                'A User may connect another AI app through a personal connection. That app reads the data the User\'s role allows, under its own terms. The Academy is responsible for the connections its Users make.']),
            ('payments', 'Fees and bookings paid through Athleo', [
                'Fees, tournament fees, court bookings and shop orders paid through Athleo are owed to the Academy. Card payments are handled by a card payment provider.',
                'Questions about an amount, a discount or a refund go to the Academy, which decides them under its own rules. Court bookings can be cancelled free of charge until the cut off the Academy sets, and the refund goes back to the card.']),
            ('billing', 'The Academy\'s subscription', [
                ('ul', ['Athleo is priced by the parts the Academy uses and the size of the Academy, in a written quote in AED.',
                        'Subscriptions renew on a recurring basis, and fees are paid in advance.',
                        'Fees do not include taxes, which are added where they apply.',
                        'If fees are not paid, we may suspend or end access.']),
                'We tell academies about price changes in advance, and they apply from the next renewal. An Academy may cancel at any time. Access stays active until the end of the current paid term. Fees for unused or cancelled Subscriptions are not refunded, unless the law requires it.']),
            ('acceptable-use', 'Acceptable use', [
                'You must not use Athleo for:',
                ('ul', ['anything unlawful, abusive or harmful, especially to children;',
                        'messages or broadcasts that are not about the academy\'s activities;',
                        'interfering with the security or working of Athleo;',
                        'copying, reverse engineering or reselling Athleo;',
                        'uploading harmful code, or content you have no right to share.']),
                'We may suspend access if these rules are broken.']),
            ('ip', 'Intellectual property', [
                'All intellectual property rights in Athleo belong to OptimaVentures, its group companies or their licensors. The Academy gets a limited, non exclusive, non transferable right to use Athleo during its Subscription. The Academy\'s own name, logo and colours stay its own.']),
            ('academy-data', 'Academy Data', [
                'The Academy owns its Academy Data. It allows us to host, process and send Academy Data only to provide Athleo. Our <a href="#privacy-policy">Privacy Policy</a> explains how we handle data.']),
            ('termination', 'Suspension and termination', [
                'We may suspend or end access straight away if fees are not paid, if these terms are broken, or if there is a security, safety or legal risk. When access ends, the Academy can ask for an export of its Academy Data within a reasonable period.']),
            ('warranty', 'No warranties', ['Athleo is provided as it is and as available. We do not promise that it will always work, or that it will be free of errors.']),
            ('liability', 'Limitation of liability', [
                'To the fullest extent UAE law allows, OptimaVentures is not liable for indirect or consequential losses. Our total liability is limited to the fees the Academy paid in the twelve (12) months before the claim.']),
            ('indemnity', 'Indemnity', ['The Academy agrees to protect OptimaVentures from claims caused by misuse of Athleo or by breaking these terms, and to cover the costs of those claims.']),
            ('website', 'Using this website', [
                'Information on this website is general and may change. Prices are given only in a written quote, in AED. Asking for a demo does not create a contract. You must not misuse the website, for example by sending false demo requests or trying to get into our systems.']),
            ('law', 'Governing law and courts', ['These terms are governed by the laws of the United Arab Emirates. The courts of Dubai, UAE, have exclusive jurisdiction over any dispute.']),
            ('changes', 'Changes to these terms', ['We may update these terms from time to time. When we do, we change the date at the top of the page and tell academies about important changes in advance. Using Athleo after a change means you accept it.']),
            ('contact', 'Contact us', contact_block('Athleo terms')),
        ])

def athleo_delete():
    return dict(key='delete-account', title='Delete your account', eb='Athleo apps', updated=UPDATED, kind='delete',
        lead='How to ask for your Athleo account, or your child\'s information, to be deleted. This covers the Ath-leo app by OptimaGeeks LLC on Google Play, the Athleo admin, coach, parent and player apps, the web admin and the booking page.',
        sections=[
            ('how', 'How to ask', [
                'Your Athleo account was set up through your academy. You can ask your academy or us.',
                ('steps', [('Ask your academy', 'An academy owner or manager can remove your account, or your child\'s profile, straight away.'),
                           ('Or ask us', 'Email %s with the subject "Delete my Athleo account", from the email address on your account. Tell us your name, your academy, the phone number on your account and what you want deleted: your whole account, or only some of your data, such as a photo or your child\'s profile. You can also message us on WhatsApp at %s.' % (mail('Delete my Athleo account'), WA_LINK)),
                           ('We check and confirm', 'We confirm it is really you, tell your academy, and finish within 30 days. We write to you when it is done.')]),
                ('cta', [('Email us to delete my account', 'mailto:%s?subject=Delete%%20my%%20Athleo%%20account' % EMAIL, 'pu'), ('Ask on WhatsApp', 'https://wa.me/%s' % WA, 'wa')])]),
            ('what', 'What is deleted and what is kept', [
                ('table', ['', 'What happens'], [
                    ['<b>Your account</b>', 'Your sign in, name, email, phone number and notification settings are deleted.'],
                    ['<b>Your devices</b>', 'The device identifiers and tokens used to send you notifications are deleted.'],
                    ['<b>Photos and files</b>', 'Photos and files you uploaded, such as transfer receipts, are deleted.'],
                    ['<b>Your child\'s profile</b>', 'Deleted with your account, together with their attendance, progress and medical notes. If your child is still enrolled, we first check with the academy, because the academy decides what it must keep.'],
                    ['<b>Fee and payment records</b>', 'Kept for as long as UAE law requires, then deleted.'],
                    ['<b>Backups</b>', 'Copies are removed as our backups expire.']]),
                'You can also ask us to delete only some of your data without closing your account.']),
            ('more', 'More about your data', ['Our <a href="#privacy-policy">Privacy Policy</a> explains what we collect, why and your rights.']),
        ])

# ---------------------------------------------------------------- page not found
def not_found(links):
    return dict(key='404', title='This page is not here', eb='Page not found', kind='404',
                lead='It may have moved, or the link may have a typo. One of these will take you where you need to go.', links=links)

# ---------------------------------------------------------------- render
def _block(b):
    if isinstance(b, str):
        return '<p>%s</p>' % b
    kind = b[0]
    if kind == 'ul':
        return '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in b[1])
    if kind == 'h3':
        return '<h3>%s</h3>' % b[1]
    if kind == 'table':
        head = ''.join('<th scope="col">%s</th>' % x for x in b[1])
        rows = ''.join('<tr>%s</tr>' % ''.join(('<th scope="row">%s</th>' if i == 0 else '<td>%s</td>') % c for i, c in enumerate(r)) for r in b[2])
        return '<div class="lg-tw"><table class="lg-tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (head, rows)
    if kind == 'steps':
        return '<ol class="lg-steps">%s</ol>' % ''.join('<li><b>%s</b><span>%s</span></li>' % (t, s) for t, s in b[1])
    if kind == 'cta':
        return '<p class="lg-cta">%s</p>' % ''.join('<a class="btn %s" href="%s"%s>%s</a>' % ('lg-pri' if k == 'pu' else 'lg-wa', h, ' target="_blank" rel="noopener"' if h.startswith('http') else '', t) for t, h, k in b[1])
    raise ValueError(kind)

def render(doc, eb_class='eb', view=True):
    """The page body for one document. eb_class is the site's eyebrow class."""
    k = doc['key']
    if doc.get('kind') == '404':
        links = ''.join('<li><a href="%s">%s</a></li>' % (h, E(t)) for t, h in doc['links'])
        body = ('<section class="lg lg-404" aria-labelledby="nfH"><div class="wrap"><p class="%s">%s</p><h1 id="nfH">%s</h1><p class="lg-lead">%s</p>'
                '<ul class="lg-nf">%s</ul></div></section>' % (eb_class, doc['eb'], doc['title'], doc['lead'], links))
    else:
        toc = ''.join('<li><a href="#%s-%s">%s</a></li>' % (k, sid, h) for sid, h, _ in doc['sections'])
        secs = ''.join('<section id="%s-%s" aria-labelledby="%s-%s-h"><h2 id="%s-%s-h">%s</h2>%s</section>' % (k, sid, k, sid, k, sid, h, ''.join(_block(b) for b in blocks))
                       for sid, h, blocks in doc['sections'])
        summ = ('<div class="lg-sum"><h2>The short version</h2><ul>%s</ul></div>' % ''.join('<li>%s</li>' % x for x in doc['summary'])) if doc.get('summary') else ''
        upd = '<p class="lg-up">Last updated: <time>%s</time></p>' % doc['updated'] if doc.get('updated') else ''
        body = ('<section class="lg" aria-labelledby="%sH"><div class="wrap">'
                '<div class="lg-head"><p class="%s">%s</p><h1 id="%sH">%s</h1><p class="lg-lead">%s</p>%s%s</div>'
                '<div class="lg-g"><nav class="lg-toc" aria-label="On this page"><p>On this page</p><ol>%s</ol></nav><div class="lg-doc">%s</div></div>'
                '</div></section>' % (k, eb_class, doc['eb'], k, doc['title'], doc['lead'], upd, summ, toc, secs))
    return body

def text_of(doc):
    """All the words of a document, for the word checks."""
    import re
    return re.sub(r'<[^>]+>', ' ', render(doc))

# One stylesheet for all three sites. Each site sets --lg-a (its accent) and --lg-t (a pale tint) and uses its own fonts and colours.
CSS = '''
/* ---------- legal pages: privacy, terms, account deletion, page not found ---------- */
.lg{padding:calc(var(--hd) + clamp(40px,6vw,88px)) 0 clamp(64px,8vw,112px)}
.lg-head{max-width:780px}
.lg-head h1{margin-top:14px;font-size:clamp(38px,5vw,60px);line-height:1.05;color:var(--ink)}
.lg-lead{margin-top:18px;font-size:clamp(17px,1.4vw,19px);line-height:1.6;color:var(--text);max-width:62ch}
.lg-up{margin-top:14px;font-size:14.5px;color:var(--muted)}
.lg-sum{margin-top:30px;padding:22px 26px 24px;border-radius:18px;background:var(--lg-t);border:1px solid var(--line)}
.lg-sum h2{font-family:inherit;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.lg-sum ul{margin-top:12px;padding-left:20px;display:grid;gap:8px;font-size:16px;line-height:1.55;color:var(--ink)}
.lg-g{display:grid;grid-template-columns:250px minmax(0,1fr);gap:clamp(32px,5vw,80px);align-items:start;margin-top:clamp(44px,5vw,72px)}
.lg-toc{position:sticky;top:calc(var(--hd) + 28px);max-height:calc(100vh - var(--hd) - 56px);overflow-y:auto}
.lg-toc>p{font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.lg-toc ol{list-style:none;margin:12px 0 0;padding:0;border-left:2px solid var(--line)}
.lg-toc a{display:block;margin-left:-2px;padding:6px 0 6px 14px;border-left:2px solid transparent;font-size:14.5px;line-height:1.4;color:var(--muted);transition:color .2s,border-color .2s}
.lg-toc a:hover{color:var(--ink);border-left-color:var(--lg-a)}
.lg-doc{max-width:780px;font-size:16.5px;line-height:1.7;color:var(--text)}
.lg-doc>section{scroll-margin-top:calc(var(--hd) + 20px)}
.lg-doc>section+section{margin-top:clamp(34px,3.5vw,46px);padding-top:clamp(30px,3vw,40px);border-top:1px solid var(--line)}
.lg-doc h2{font-size:clamp(23px,2.2vw,29px);line-height:1.2;color:var(--ink)}
.lg-doc h3{margin-top:22px;font-family:inherit;font-size:17px;font-weight:700;color:var(--ink)}
.lg-doc p{margin-top:12px}
.lg-doc ul{margin-top:12px;padding-left:22px;display:grid;gap:8px}
.lg-doc li::marker{color:var(--lg-a)}
.lg-doc a:not(.btn){color:var(--lg-a);font-weight:600;text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}
.lg-doc b{color:var(--ink);font-weight:600}
.lg-tw{margin-top:16px;overflow-x:auto;border:1px solid var(--line);border-radius:14px}
.lg-tbl{width:100%;border-collapse:collapse;font-size:15px;line-height:1.55}
.lg-tbl th,.lg-tbl td{padding:14px 16px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
.lg-tbl tr:last-child th,.lg-tbl tr:last-child td{border-bottom:0}
.lg-tbl thead th{background:var(--lg-t);font-size:12.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.lg-tbl tbody th{width:34%;font-weight:600;color:var(--ink)}
.lg-steps{list-style:none;counter-reset:st;margin-top:18px;padding:0;display:grid;gap:12px}
.lg-steps li{counter-increment:st;position:relative;padding:18px 20px 18px 66px;border-radius:16px;background:var(--lg-t);border:1px solid var(--line)}
.lg-steps li::before{content:counter(st);position:absolute;left:18px;top:16px;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:var(--lg-a);color:#fff;font-weight:700;font-size:15px}
.lg-steps b{display:block;font-size:17px;color:var(--ink)}
.lg-steps span{display:block;margin-top:4px}
.lg-cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.lg-cta .btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:12px 22px;border-radius:999px;font-weight:600;text-decoration:none}
.lg-cta .lg-pri{background:var(--lg-a);color:#fff}
.lg-cta .lg-wa{background:#fff;color:var(--ink);border:1px solid var(--line)}
.lg-404 .wrap{max-width:820px}
.lg-404 h1{margin-top:14px;font-size:clamp(40px,6vw,72px);line-height:1.02;color:var(--ink)}
.lg-nf{list-style:none;margin:30px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.lg-nf a{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:56px;padding:14px 18px;border-radius:14px;background:var(--lg-t);border:1px solid var(--line);font-weight:600;color:var(--ink)}
.lg-nf a::after{content:"";width:8px;height:8px;border-top:2px solid var(--lg-a);border-right:2px solid var(--lg-a);transform:rotate(45deg);flex:none}
.lg-nf a:hover{border-color:var(--lg-a)}
@media(max-width:960px){.lg-g{grid-template-columns:minmax(0,1fr)}.lg-toc{position:static;max-height:none;padding:18px 20px;border-radius:16px;background:var(--lg-t);border:1px solid var(--line)}.lg-toc ol{columns:2;column-gap:24px;border-left:0}.lg-toc li{break-inside:avoid}.lg-toc a{padding-left:0;border-left:0;margin-left:0}}
@media(max-width:560px){.lg-toc ol{columns:1}.lg-doc{font-size:16px}.lg-steps li{padding:16px 16px 16px 58px}.lg-steps li::before{left:14px}.lg-tbl tbody th{width:40%}.lg-nf{grid-template-columns:minmax(0,1fr)}.lg-sum{padding:18px 20px 20px}}
@media print{.hdr,.ft,.lg-toc,.waf,.wa-float{display:none!important}.lg{padding-top:0}.lg-g{display:block}}
'''
