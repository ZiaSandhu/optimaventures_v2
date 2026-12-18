# OptimaVentures website

The company website for OptimaVentures (optimaventures.ae): home, About, Optima CRM, Athleo, Contact, Privacy Policy and Terms.
The pages are static. One small Node server (`server/`) receives the demo requests and passes them to Optima CRM.

## What is in this repo

| Folder | What it is |
|---|---|
| `dist/` | The finished website. Upload this folder to the web host. |
| `preview/index.html` | The whole site in one file, with pages on `#` links. Handy for a quick look or for sharing. |
| `src/parts/` | The source of each page (HTML, its CSS and the site JavaScript in `90_js.html`). |
| `src/assets/` | Images, fonts and social share images used by the site. |
| `src/logos/`, `src/testimonials.json` | Client logos and the two approved client quotes. |
| `src/tools/gen_detail.py` | Writes the detailed sections of the Optima CRM and Athleo pages. |
| `src/build.py` | Builds `dist/` and `preview/` from `src/`. |
| `legal/legal.py` | The words of the Privacy Policy, Terms and 404 pages. The same file is in `optima-crm-website/src/` and `athleo-website/src/`; when you change one, copy it to the other two. |
| `optima-crm-site/`, `optima-crm-site-v3/` | The older Optima CRM product site designs (V1 and V3), served by the `crm-web` container until V4 is live. |
| `server/` | The small Node server: it serves `dist/` and sends demo requests to Optima CRM. The same `server.js` is in the other two projects. |
| `Dockerfile`, `docker-compose.yml` | Run the site in a container on the server. |

## The other two websites

Optima CRM V4 and Athleo are separate projects, each with its own git repository and Docker setup. They sit next to this folder:

| Folder | Site | Container port |
|---|---|---|
| `../optima-crm-website` | Optima CRM product site, V4 (me.optima-crm.com) | 3110 |
| `../athleo-website` | Athleo product site (goathleo.com) | 3109 |

This project keeps the company site (port 3107) and the older Optima CRM designs V1 and V3 (`crm-web`, port 3108).

## Build

Python 3 is all you need (no packages to install).

```bash
cd src
python3 tools/gen_detail.py   # only after editing the product page content in tools/gen_detail.py
python3 build.py              # writes ../dist and ../preview
```

Edit the files in `src/`, then build. Do not edit `dist/` by hand, because the next build replaces it.

## Contact form and Optima CRM

The demo forms (the Contact page and the side panel opened by every "Book a demo" button) send each request to our own server at `POST /api/lead`.
The server (`server/server.js`) adds the Optima CRM user and the source, and sends the lead to Optima CRM as a Quick Lead:
`POST https://stage.optima-crm.io/v3/accounts/quick-lead?user=CRM_USER` while testing, and `https://app.optima-crm.io/...` once live (set by `CRM_URL`).
The CRM user ID lives only on the server, so it never appears in the website's code.

For real estate, the form asks the same five questions as our Facebook lead forms, so website leads are scored the same way:

- **Question 1 and question 2** depend on the part of Optima CRM the visitor came from:
  - from the Brokerage, Property Management or Developer part, they get that campaign's questions;
  - anywhere else, they get the general questions, where question 2 depends on the answer to question 1 (an individual agent skips it).
- **Your role, when they want to start, and company name** are the same for everyone.
- **Name, email and phone** are asked on every form.

Answers are sent exactly as worded in the Facebook forms. On the page, ranges read "10 to 50" instead of "10–50".
Athleo and "Something else" keep the short form.

What the server sends to Optima CRM:

| API field | From the form |
|---|---|
| `full_name`, `forename`, `surname` | Full name (first word as forename, the rest as surname) |
| `email` | Work email |
| `mobile` | Country code and phone, as digits (for example 971501234567). A leading 0 after the country code is dropped. |
| `message` | One line per answer, for example "Units you manage: 100–500", "Role: Owner / Director", "Start: This month", "Company: …", then their message |
| `source` | `ov-website` |
| `e_meta` | `source`, `form`, `interest`, `module`, `page`, and for real estate `lead_form` (general or the part they came from), `business`, `size_question`, `size`, `role`, `start`, `company` |

The server also:

- accepts requests only from the site's own domain (`ALLOWED_ORIGINS`);
- allows 5 requests per visitor every 10 minutes;
- quietly drops requests where the hidden `website` field (a bot trap) is filled;
- refuses requests without a name, or without an email or phone.

If Optima CRM refuses the lead or cannot be reached, the visitor sees a message with a WhatsApp button that carries their request, and the server logs the reason.

The one file preview (`preview/index.html`) never sends anything. It tells the visitor the form is not connected.

The newsletter form in the footer is separate. It is not a lead (the CRM needs a name), so it has its own `NEWSLETTER_URL` in `src/parts/90_js.html` and stays in preview mode until a list is chosen.

## Run it on the server (Docker)

The site runs in one small container (`Dockerfile`, `docker-compose.yml`). Nothing needs installing on the server besides Docker.

1. Clone the repo on the server and create `server/.env` from `server/.env.example` (at least `CRM_USER`). It is read when the container starts and is never copied into the image.
2. Start it: `docker compose up -d --build`. The site answers on `http://127.0.0.1:3107`, on that server only. If 3107 is taken, start with `WEB_PORT=3110 docker compose up -d --build`.
3. Point the domain at it with your reverse proxy. For Nginx, see `server/nginx.conf.example`. For a proxy that runs in Docker (such as Nginx Proxy Manager or Traefik), point it at container `optimaventures-web`, port 3107.
4. Turn on HTTPS in the proxy, for example `sudo certbot --nginx -d optimaventures.ae -d www.optimaventures.ae`.

Day to day:

- **Update the site:** `git pull && docker compose up -d --build`.
- **After changing `server/.env`:** `docker compose up -d --force-recreate`.
- **Live log, including refused leads:** `docker compose logs -f`.

## Before launch

- Set `CRM_USER` in `server/.env` on the VPS, then send one test lead and check it arrives in the staging CRM.
- At launch, set `CRM_URL=https://app.optima-crm.io/v3/accounts/quick-lead` in `server/.env` and restart the server.
- Confirm the domain `optimaventures.ae` (used in `src/build.py` for links, the sitemap and share images).
- Optional: analytics, tour videos in `dist/videos/`, and App Store and Google Play links.

## Search engines

What the build and the server already do:
- Every page has its own title, description, canonical address, social preview (Open Graph and Twitter) and structured data (organisation, website and product, plus the questions on pages that have them). The page not found is marked noindex.
- `sitemap.xml` lists every page with the date it last changed. `src/lastmod.json` remembers those dates, so a page's date only moves when that page changes: commit it with the site.
- `robots.txt` lets every search engine in and points to the sitemap.
- Every photo carries its width and height, and has alt text or is marked as decoration.
- The server sends pages, styles and scripts compressed, sends `www.optimaventures.ae` to `optimaventures.ae` with a permanent redirect, and adds the missing slash to page addresses.

Once the site is live:
1. Add it to Google Search Console and verify it. The simplest way is a Domain property, verified with a DNS record at your domain provider.
2. In Search Console, submit `https://optimaventures.ae/sitemap.xml`.
3. In Bing Webmaster Tools, import the site from Search Console.

Files that must sit at the site's root as they are (a Google or Bing verification file) go in `src/root/`. The build copies them into `dist/`.
