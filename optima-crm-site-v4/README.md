# Optima CRM product site, V4 (the building, messy desks and people stories)

The fourth design for the Optima CRM site in the UAE and the GCC. V3 (`optima-crm-site-v3/`) brought in the real photos. V4 keeps those photos and tells each part its own story with illustrated people:

- **The menu** sits inside the photo at the top of each page and turns solid once you scroll.
- **The home page:**
  - In the hero, "Brokerages", "Property managers", "Developers" and "Lead Management" are links to their pages.
  - Below it are four tall photos, one per part. The one you point at opens to show its problem, what changes, a real screen and a link to its page. They take turns on their own until you point at one.
  - The cutaway building of the first V4 is no longer on the page; `src/tools/building.py` only supplies the headlines now.
- **Each part page** opens on its photo, then:
  1. **Sound familiar?** Today's messy desk. Drag the handle and the same desk is calm with Optima CRM (drawn, not a screenshot).
  2. **Hand to hand.** People pass the work along in five steps (owner, office, tenant and technician, for example). Press a step to jump to it.
- **Ola R Abbas's video** from the current site is on the home, Lead Management and Brokerage pages.
- **No screens or interface anywhere (Ali, 16 Dec 2026):** competitors copy what they can see. Heroes show the part's moments as cards on a photo; the desk after-state is drawn; the home panels and app cards are words only.
- **What each part does for you:** six main features per part, each with its benefit and what it includes, from `src/tools/benefits.py`. Property Management also has Project Inventory described in four cards, and Ask Optima, the AI assistant, is the main selling point (Ali, 17 Dec 2026): the home hero is about it ("Just ask. Optima CRM does the work."; no voice claim until voice input is confirmed live, with Ask Optima's work across the four parts on the photo) and no longer repeats the four kinds of business, which the doors further down show. On home and every part page the AI section comes straight after the hero, part page heroes link to it and lead with its card, and the menu has "AI". Each part has its own AI jobs ("Ask it to do the work" and "Ask it for the report") and an example conversation; the home page is generic, not platform based (Ali, 17 Dec 2026): generic hero cards, generic AI jobs and example, generic questions (`HOME_FAQ`), and the four doors are short signposts to the platform pages, where the detail is. Words in `src/tools/benefits.py` (AI_PART, AI_HOME, AI_POINTS, AI_FAQ). Brokerage jobs are Ali's own list; the other parts follow the same idea from their live features, for Ali to confirm. It always asks before it changes anything, works inside Optima CRM and does not send messages to clients, so the site does not say it does.
- **Social preview images** (`src/assets/og/`) are taken from the pages themselves, so they show no screens either.

## Pages

| Address | Page |
|---|---|
| `/` | Home: the building, Ola's video, clients, apps, setup, questions |
| `/lead-management/` | Lead Management |
| `/brokerage-platform/` | Brokerage Platform |
| `/property-management/` | Property Management |
| `/developer-platform/` | Developer Platform |
| `/mobile-apps/` | Agent, owner and tenant apps |
| `/book-a-demo/` | Demo form, and how pricing works (`#pricing`) |

## Where things are

- `src/tools/people.py`: the illustrated people. They are drawn here, without faces, and each arm, leg and head can move.
- `src/tools/building.py`: headlines for the four parts (the building drawing itself is no longer used).
- `src/tools/desks.py`: the four messy desks and the "Today / With Optima CRM" lines.
- `src/tools/scenes.py`: the four hand to hand stories, five steps each.
  - The names, units and dates in them are examples, and each picture says so.
- `src/tools/v4pages.py`: puts the pages together.
- `src/tools/v4.js`: plays the stories, moves the desk handle and the building camera, and blends the menu into the photo.
  - With "reduce motion" turned on, everything shows without movement.
- `src/css/v4.css`: the V4 styles.
- `src/assets/video/`: Ola's video (from me.optima-crm.com) and its still.

The product words still come from the company site's approved Optima CRM page, through `src/tools/source.py`.

## Build

```bash
cd optima-crm-site-v4/src/tools
python3 make_parts.py
cd .. && python3 build.py      # writes ../dist (the live site) and ../preview/index.html
```

## Run V4

The `crm-web` service serves V1 unless told otherwise. To serve V4, put this line in the `.env` file next to `docker-compose.yml` on the server, then run `docker compose up -d --build`:

```
CRM_SITE_DIR=optima-crm-site-v4/dist
```

`server/server.js` now sends files in parts when asked (a "Range" request). iPhones need this to play the video. The company site is unaffected.
