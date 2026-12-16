# OptimaVentures website

The company website for OptimaVentures (optimaventures.ae): home, About, Optima CRM, Athleo and Contact.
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
| `server/` | The small Node server: it serves `dist/` and sends demo requests to Optima CRM. `install.sh` sets it up as a service. |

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

What the server sends to Optima CRM:

| API field | From the form |
|---|---|
| `full_name`, `forename`, `surname` | Full name (first word as forename, the rest as surname) |
| `email` | Work email |
| `mobile` | Country code and phone, as digits (for example 971501234567). A leading 0 after the country code is dropped. |
| `message` | What they want a demo of, plus company, team size, location and their message |
| `source` | `ov-website` |
| `e_meta` | `source`, `form` (contact page or demo panel), `interest`, `module`, `business_type`, `company`, `team_size`, `location`, `page` |

The server also:

- accepts requests only from the site's own domain (`ALLOWED_ORIGINS`);
- allows 5 requests per visitor every 10 minutes;
- quietly drops requests where the hidden `website` field (a bot trap) is filled;
- refuses requests without a name, or without an email or phone.

If Optima CRM refuses the lead or cannot be reached, the visitor sees a message with a WhatsApp button that carries their request, and the server logs the reason.

The one file preview (`preview/index.html`) never sends anything. It tells the visitor the form is not connected.

The newsletter form in the footer is separate. It is not a lead (the CRM needs a name), so it has its own `NEWSLETTER_URL` in `src/parts/90_js.html` and stays in preview mode until a list is chosen.

## Run it on the VPS

Needs Node 18 or newer. There are no packages to install.

1. Clone the repo on the server and create `server/.env` from `server/.env.example`. Set `CRM_USER`, and a `PORT` no other program uses (3107 by default).
2. From the project folder, run `bash server/install.sh`. It installs the server as a systemd service that runs in the background and starts again after a reboot. It also checks Node, `.env` and the port, and prints what to add to Nginx.
3. Point the domain at it with Nginx (see `server/nginx.conf.example`): Nginx handles the domain and HTTPS and passes every request to the server. The server serves the pages from `dist/` and handles `/api/lead`.
4. For HTTPS, run `sudo certbot --nginx -d optimaventures.ae -d www.optimaventures.ae`.

Day to day:

- **Update the site:** `git pull` in the project folder. Page changes are live straight away.
- **After changing `server/.env` or `server/server.js`:** `sudo systemctl restart optimaventures-web`.
- **Live log, including refused leads:** `sudo journalctl -u optimaventures-web -f`.

## Before launch

- Set `CRM_USER` in `server/.env` on the VPS, then send one test lead and check it arrives in the staging CRM.
- At launch, set `CRM_URL=https://app.optima-crm.io/v3/accounts/quick-lead` in `server/.env` and restart the server.
- Confirm the domain `optimaventures.ae` (used in `src/build.py` for links, the sitemap and share images).
- Optional: analytics, tour videos in `dist/videos/`, and App Store and Google Play links.
