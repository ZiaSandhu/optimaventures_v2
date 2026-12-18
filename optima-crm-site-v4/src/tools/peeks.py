"""Small, tight crops of real Optima CRM screens for the feature cards.

Each part keeps one full signature screen (its hero, and Project Inventory for property managers).
The features show only the piece of a screen that proves them; the full tour is for the demo.
Boxes are (x0, y0, x1, y1) in the source image's pixels. Every crop is made 2:1 so the cards line up.
Sources: assets/*.webp (earlier screens) and assets/shots/*.webp (taken 16 Dec 2026 from the demo environments).
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', 'assets')
OUT = 'peek'          # assets/peek/<part>-<n>.webp
MAX_W = 720           # about twice the card width

PEEK = {
    'lead-management': {
        'Portal leads': ('app-agent-inquiries.webp', (20, 830, 620, 1130)),
        'Facebook and Instagram lead ads': ('crm-leads-hd.webp', (360, 245, 920, 525)),
        'WhatsApp and website forms': ('shots/lm-dashboard.webp', (830, 515, 1560, 860)),
        'Follow up reminders': ('shots/lm-tasks.webp', (1000, 320, 1560, 600)),
        'Contact rate by agent': ('shots/lm-dashboard.webp', (55, 380, 780, 740)),
        'Account pipeline': ('crm-leads-hd.webp', (1010, 180, 1830, 590)),
        'Why leads were lost': ('crm-leads-hd.webp', (1010, 480, 1830, 890)),
        'Campaigns': ('shots/bp-campaigns.webp', (0, 0, 832, 416)),
        'Tasks and meetings': ('shots/bp-calendar.webp', (240, 600, 1040, 1000)),
    },
    'brokerage-platform': {
        'One listing hub': ('crm-listings-hd.webp', (60, 390, 1000, 860)),
        'Portal publishing': ('crm-listings-hd.webp', (0, 0, 1200, 600)),
        'Status on every portal': ('crm-listings-hd.webp', (800, 360, 1500, 710)),
        'Leads by portal': ('crm-listings-hd.webp', (1060, 330, 1880, 740)),
        'Deal pipeline': ('shots/bp-deals.webp', (815, 655, 1505, 1000)),
        'Finance': ('shots/bp-invoices.webp', (770, 500, 1530, 880)),
        'Commission tracking': ('shots/bp-commissions.webp', (760, 500, 1520, 880)),
        'Agent activity': ('shots/bp-dashboard.webp', (55, 380, 780, 740)),
        'Campaigns': ('shots/bp-campaigns.webp', (0, 0, 832, 416)),
        'Calendar and tasks': ('shots/bp-calendar.webp', (240, 600, 1040, 1000)),
    },
    'property-management': {
        'Project Inventory': ('shots/pm-occupancy.webp', (560, 330, 1300, 700)),
        'Tenancy contracts': ('crm-contracts-hd.webp', (560, 260, 1860, 910)),
        'Lease quotations': ('shots/pm-quotations.webp', (760, 500, 1560, 900)),
        'Management agreements': ('shots/pm-agreements.webp', (735, 310, 1560, 722)),
        'Approvals': ('crm-contracts-hd.webp', (880, 100, 1860, 590)),
        'Ejari': ('app-tenant-home.webp', (0, 245, 640, 565)),
        'Post dated cheques': ('app-tenant-payments.webp', (0, 660, 640, 980)),
        'Rent collection': ('shots/pm-collections.webp', (840, 250, 1560, 610)),
        'Renewals': ('shots/pm-renewals.webp', (500, 255, 1300, 655)),
        'Maintenance and cleaning': ('shots/pm-maintenance.webp', (500, 255, 1300, 655)),
        'Owner app': ('app-owner-home.webp', (0, 500, 640, 820)),
        'Tenant app': ('app-tenant-home.webp', (0, 900, 640, 1220)),
        'Payment schedules': ('crm-contracts-hd.webp', (60, 300, 940, 740)),
    },
    'developer-platform': {
        'Unit inventory': ('crm-inventory-hd.webp', (60, 20, 1300, 640)),
        'Sales offers': ('shots/dev-offers.webp', (880, 480, 1560, 820)),
        'Reservations': ('shots/dev-reservations.webp', (900, 500, 1560, 830)),
        'Payment plans': ('shots/dev-payplan.webp', (480, 470, 1110, 785)),
        'Collections': ('shots/dev-collections.webp', (50, 200, 800, 575)),
        'Approvals': ('shots/dev-approvals.webp', (380, 330, 1500, 890)),
        'Broker commissions': ('shots/dev-commissions.webp', (760, 500, 1520, 880)),
    },
}


def two_to_one(box, size):
    """Grow the shorter side so the box is exactly 2:1, staying inside the image."""
    x0, y0, x1, y1 = box
    W, H = size
    w, h = x1 - x0, y1 - y0
    if w > 2 * h:                      # too wide: add height below, then above
        need = w // 2 - h
        y1 = min(H, y1 + need); y0 = max(0, y0 - (w // 2 - (y1 - y0)))
    elif w < 2 * h:                    # too tall: add width right, then left
        need = 2 * h - w
        x1 = min(W, x1 + need); x0 = max(0, x0 - (2 * h - (x1 - x0)))
    w, h = x1 - x0, y1 - y0
    if w > 2 * h: x1 = x0 + 2 * h      # still off at an image edge: trim
    elif w < 2 * h: y1 = y0 + w // 2
    return x0, y0, x1, y1


def peek(k, title):
    """Path (under assets/) of the crop for this feature, made if needed; None if it has none."""
    p = PEEK.get(k, {}).get(title)
    if not p:
        return None
    src, box = p
    n = list(PEEK[k]).index(title) + 1
    rel = '%s/%s-%02d.webp' % (OUT, k.split('-')[0], n)
    out = os.path.join(ASSETS, rel)
    srcp = os.path.join(ASSETS, src)
    if not os.path.exists(out) or os.path.getmtime(out) < max(os.path.getmtime(srcp), os.path.getmtime(__file__)):
        os.makedirs(os.path.dirname(out), exist_ok=True)
        im = Image.open(srcp).convert('RGB')
        im = im.crop(two_to_one(box, im.size))
        if im.width > MAX_W:
            im = im.resize((MAX_W, MAX_W // 2), Image.LANCZOS)
        im.save(out, 'WEBP', quality=86, method=6)
    return rel
