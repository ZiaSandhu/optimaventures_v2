#!/usr/bin/env bash
# Installs the website server as a systemd service: it runs in the background,
# restarts if it stops, and starts again after a reboot.
#
# Run from the project folder, as your normal user (it asks for sudo when needed):
#   bash server/install.sh
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NAME=optimaventures-web
RUN_AS="$(id -un)"
NODE="$(command -v node || true)"
ENV_FILE="$DIR/server/.env"

[ -n "$NODE" ] || { echo "Node is not installed for $RUN_AS. Install Node 18 or newer first."; exit 1; }
MAJOR="$("$NODE" -p 'process.versions.node.split(".")[0]')"
[ "$MAJOR" -ge 18 ] || { echo "Node $("$NODE" -v) is too old. Node 18 or newer is needed."; exit 1; }
[ -f "$ENV_FILE" ] || { echo "Missing $ENV_FILE. Copy server/.env.example to server/.env and fill it in."; exit 1; }
grep -q '^CRM_USER=.\+' "$ENV_FILE" || { echo "Set CRM_USER in $ENV_FILE first."; exit 1; }

PORT="$(grep -E '^PORT=' "$ENV_FILE" | tail -1 | cut -d= -f2 | tr -d '[:space:]"'"'" || true)"
PORT="${PORT:-3107}"
if sudo systemctl is-active --quiet "$NAME" 2>/dev/null; then
  echo "Updating the running service"
elif ss -ltn 2>/dev/null | awk '{print $4}' | grep -Eq "[:.]$PORT\$"; then
  echo "Port $PORT is already used by another program. Set a free PORT in server/.env (for example 3107 or 3110) and run this again."
  exit 1
fi

sudo tee "/etc/systemd/system/$NAME.service" >/dev/null <<UNIT
[Unit]
Description=OptimaVentures website server
After=network.target

[Service]
WorkingDirectory=$DIR
ExecStart=$NODE $DIR/server/server.js
Restart=always
RestartSec=3
User=$RUN_AS
Environment=NODE_ENV=production

[Install]
WantedBy=multi-user.target
UNIT

sudo systemctl daemon-reload
sudo systemctl enable "$NAME" >/dev/null 2>&1
sudo systemctl restart "$NAME"
sleep 2

if curl -fsS -o /dev/null "http://127.0.0.1:$PORT/"; then
  echo "Running: the site answers on http://127.0.0.1:$PORT (only on this server)."
else
  echo "The service did not answer. Last log lines:"
  sudo journalctl -u "$NAME" -n 20 --no-pager
  exit 1
fi
sudo journalctl -u "$NAME" -n 3 --no-pager | tail -1

cat <<NEXT

Next: point the domain at it. Add this to your web server (Nginx shown, see server/nginx.conf.example):

    location / {
        proxy_pass http://127.0.0.1:$PORT;
        proxy_set_header Host \$host;
        proxy_set_header X-Forwarded-For \$remote_addr;
    }

Useful commands:
  sudo systemctl status $NAME        is it running
  sudo journalctl -u $NAME -f        live log (shows refused leads)
  sudo systemctl restart $NAME       after changing server/.env or server.js
NEXT
