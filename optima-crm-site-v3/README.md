# Optima CRM product site, V3 (real photos and scroll story)

The third design for the Optima CRM site in the UAE and the GCC. V1 (`optima-crm-site/`) uses the OptimaVentures blade design. V2 (`optima-crm-site-v2/`) was a drawn skyline draft of the home page only. V3 uses real photos of the city and a scroll story that follows one deal from the first lead to the commission.

Pages, words, demo form and server are the same as V1. Only the design changed.

## Pages

| Address | Page |
|---|---|
| `/` | Home: Marina hero, the scroll story of one deal, the four parts, the screens, the apps |
| `/lead-management/` | Lead Management |
| `/brokerage-platform/` | Brokerage Platform |
| `/property-management/` | Property Management |
| `/developer-platform/` | Developer Platform |
| `/mobile-apps/` | Agent, owner and tenant apps |
| `/book-a-demo/` | Demo form, and how pricing works (`#pricing`) |

## Photos

Seven photos from Unsplash, free to use under the Unsplash License. Brand signs on buildings were removed. Photographers and links are in `src/assets/photos/CREDITS.md`. Before adding a photo, check it has no faces, no brand signs and no landmark as the main subject.

## Where things are

- `src/tools/v3home.py`: the home page (hero, the story's seven steps, audience cards, screen gallery, apps).
- `src/tools/pages.py`: the part pages and the apps page.
- `src/tools/pages.js`: the scroll and 3D movement. It writes the scroll position into CSS variables. With "reduce motion" turned on, everything shows without movement.
- `src/css/home3.css` and `src/css/pages.css`: the V3 styles.
- `src/tools/source.py`: reads the approved product words and screens from the company site (`src/parts/30_crm.html` at the top of this repo), so the two sites never disagree.

## Build

```bash
cd optima-crm-site-v3/src
python3 tools/make_parts.py   # page parts
python3 build.py              # writes ../dist (the live site) and ../preview/index.html (one file preview)
```

The live address is set in `build.py` (`DOMAIN`, default `https://me.optima-crm.com`). To build for another address, run `SITE_DOMAIN=https://example.com python3 build.py`.

## Run V3 instead of V1

The `crm-web` service in `docker-compose.yml` serves V1 by default. To serve V3, set this in the shell or in a `.env` file next to `docker-compose.yml`, then run `docker compose up -d --build`:

```
CRM_SITE_DIR=optima-crm-site-v3/dist
```

Demo requests go through the server's `/api/lead`, the same as V1. The CRM user ID stays in `server/.env` on the server and never reaches the browser.
