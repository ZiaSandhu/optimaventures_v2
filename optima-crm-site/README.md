# Optima CRM product site

The website for Optima CRM in the UAE and the GCC. It uses the same blade design, build steps and server as the OptimaVentures site in this repo.

## Pages

| Address | Page |
|---|---|
| `/` | Home |
| `/lead-management/` | Lead Management |
| `/brokerage-platform/` | Brokerage Platform |
| `/property-management/` | Property Management |
| `/developer-platform/` | Developer Platform |
| `/mobile-apps/` | Agent, owner and tenant apps |
| `/book-a-demo/` | Demo form, and how pricing works (`#pricing`) |

## Where the words come from

The product words and screens are read from the company site's approved Optima CRM page (`src/parts/30_crm.html` at the top of this repo) by `src/tools/make_parts.py`. When that page changes, update this site with the two commands below.

## Build

```bash
cd optima-crm-site/src
python3 tools/make_parts.py   # page parts from the company site's Optima CRM page
python3 build.py              # writes ../dist (the live site) and ../preview/index.html (one file preview)
```

The live address is set in `build.py` (`DOMAIN`, default `https://me.optima-crm.com`). To build for another address, run `SITE_DOMAIN=https://example.com python3 build.py`.

## Run

The same Docker image serves both sites. `docker compose up -d --build` starts:

- `web`: optimaventures.ae on port 3107
- `crm-web`: this site on port 3108. Its demo requests reach Optima CRM with the source value `optima-crm-website`.

Settings for `crm-web` (all optional, set them in the shell or in a `.env` file next to `docker-compose.yml`):

- `CRM_SITE_SOURCE`: the source value in the CRM (default `optima-crm-website`)
- `CRM_SITE_ORIGINS`: the site's address, so only its own pages can send demo requests (default `https://me.optima-crm.com`)
- `CRM_WEB_PORT`: the port Nginx connects to (default 3108)

The CRM user ID and CRM address are shared with the company site through `server/.env`.

For Nginx, see `server/nginx-optima-crm.conf.example`.
