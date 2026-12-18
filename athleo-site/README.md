# Athleo product site (V1)

The website for Athleo, the sports academy app from OptimaVentures. It follows the Optima CRM V4 site's approach:
- Ask Optima's counterpart, the **AI Assistant**, is the main selling point.
- The home page is general; the detail is on the Features page.
- Benefits are told in words, with sports photos and drawings, and **no app screens anywhere** (competitors copy what they can see).

## Pages
| Page | Address | What is on it |
|---|---|---|
| Home | `/` | Hero ("Just ask. Athleo does the admin."), sports, AI Assistant, the drag comparison, one month hand to hand, what it does, roles, apps, getting started, questions |
| Features | `/features/` | Every part as a drawing with four short points: fees, schedules, attendance, progress and MVP awards, tournaments, court booking, promotions, branches and brand. The full detail for each part sits in a folded "Everything in ..." panel |
| Book a demo | `/book-a-demo/` | Demo form, what happens next, how pricing works (`#pricing`), WhatsApp, email, office |

## Build
```
cd src
python3 build.py      # writes ../dist (the live site) and ../preview (one file preview with its assets)
```
- **`src/content.py`:** every word on the site, with its sources at the top.
- **`src/build.py`:** the pages, the "Sound familiar?" drawings and the build.
- **`src/feature_art.py`:** the eight Features page drawings (SVG, drawn in code, never screenshots). Each one plays once as it scrolls into view.
- **`src/tools/hero_reel.py`:** crops and darkens the hero reel photos.
- **`src/css/athleo.css`, `src/js/athleo.js`:** the look and the behaviour.

The build warns about dashes used as connectors and about buzzwords.

## Adding text for search engines (Features page)
The Features page leads with drawings, and keeps the reading text out of the way. Search engines still read all of it.
- **For one part (fees, schedules and so on):** in `src/content.py`, find that part in `AREAS` and add sentences to its `seo` list. For example: `seo=['Athleo handles monthly fees for sports academies in Dubai ...']`.
  - They appear first in that part's "Everything in ..." panel, above "How it goes" and "What it includes".
  - The panel is closed until a visitor opens it. Google reads folded text like this.
- **For the whole page:** fill `FEATURES_SEO` in `src/content.py` with a heading (`h2`) and paragraphs (`paras`). It shows as a short text section before the "Book a demo" band.
- **To publish:** rebuild with `python3 build.py`. Keep to the site's rules: plain words, no dashes as connectors, and only features that are live.

## Where the words come from
Nothing else is used:
- **The Athleo page on optimaventures.ae** (`src/parts/40_athleo.html` in this repo), the approved wording.
- **goathleo.com**, the old product site, read on 17 Dec 2026.
- **Ali's answers on 17 Dec 2026:**
  - **The AI Assistant is live.** It:
    - answers questions and gives reports;
    - creates and updates records;
    - sends broadcasts and reminders;
    - writes development reviews.

    Owners and managers use it in the web console, and coaches in the coach app. It always asks before it changes or sends anything.
  - **Live features:** court booking, promotions, MVP awards and white label are all live.
  - **Screens:** none.
  - **WhatsApp:** +971 50 875 0960.

The names and numbers in the examples (Adam, the under 12 group, pitch 2) are examples, not client data.

## Photos and fonts
- **Photos:** six from Unsplash (Unsplash License), with no faces and no brand marks. See `src/assets/photos/CREDITS.md`.
  - The hero sky was recoloured to Athleo navy.
  - The hockey photo was cropped to remove advertising boards.
- **Fonts:** Outfit (Athleo's own font) and Inter, both under the SIL Open Font License.
- **Logo:** the Athleo "A" mark, taken from goathleo.com's icon.

## Demo requests
The form posts to `/api/lead` on our own server (`server/server.js`), which sends it to Optima CRM as a Quick Lead:
- **Lead text:** "Demo of Athleo (sport)", with the academy name, the number of players, the location and the message.
- **Source value:** `athleo-website`, to confirm it exists in Optima CRM.
- **Honeypot:** the hidden website field. If it is filled, nothing is sent.
- **If sending fails:** the details stay in the form, and WhatsApp opens with a prepared message.
- **The preview never sends anything.**

Tested on 17 Dec 2026 against a local stand-in for the CRM: the lead arrived with the right fields, the honeypot sent nothing, and the failure state kept the details.

## Going live
- **Docker:** the `athleo-web` service in `docker-compose.yml` serves `athleo-site/dist` on port 3109.
  - Set these in `.env` if the defaults are wrong:
    - `ATHLEO_SITE_ORIGINS` (default `https://goathleo.com,https://www.goathleo.com`);
    - `ATHLEO_SITE_SOURCE` (default `athleo-website`).
  - Point Nginx for the Athleo domain at `127.0.0.1:3109`.
- **Domain:** the canonical address and sitemap use `https://goathleo.com`. Change it with `SITE_DOMAIN` when building if the site goes elsewhere.
- **goathleo.com today:** it serves the old site, with the app at `app.goathleo.com`. The new site replaces only the marketing pages.

## Open
- Confirm the domain, and whether this replaces goathleo.com.
- Confirm the lead source value in the CRM.
- Add the App Store link; only the Google Play link is known.
- Confirm Athleo's own Privacy and Terms pages. The links point to me.optima-crm.com, as goathleo.com does today.
- Client logos and quotes, when approved.
