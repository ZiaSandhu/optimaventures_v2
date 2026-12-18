# The OptimaVentures website in one small container: it serves the built site (dist/)
# and sends demo requests from /api/lead to Optima CRM. Settings come from server/.env at run time.
# The same image also serves the older Optima CRM product site designs (optima-crm-site/dist, V1, and optima-crm-site-v3/dist) when SITE_DIR says so.
# Optima CRM V4 and Athleo are separate projects now: optima-crm-website and athleo-website, each with its own Dockerfile.
FROM node:22-alpine
WORKDIR /app
COPY server/server.js server/server.js
COPY dist dist
COPY optima-crm-site/dist optima-crm-site/dist
COPY optima-crm-site-v3/dist optima-crm-site-v3/dist
ENV NODE_ENV=production HOST=0.0.0.0 PORT=3107
USER node
EXPOSE 3107
HEALTHCHECK --interval=30s --timeout=5s --retries=3 CMD wget -q -O /dev/null http://127.0.0.1:3107/ || exit 1
CMD ["node", "server/server.js"]
