#!/usr/bin/env bash
# ===========================================================================
# 0x3bdo Academy — PocketBase installer (Ubuntu/Debian VPS)
# Downloads PocketBase, installs it as a systemd service behind Caddy (HTTPS).
# Run as root (or with sudo) on a fresh server:
#     sudo API_DOMAIN=api.your-domain.com bash install.sh
# ===========================================================================
set -euo pipefail

PB_VERSION="${PB_VERSION:-0.22.21}"
PB_USER="${PB_USER:-pocketbase}"
PB_DIR="${PB_DIR:-/opt/pocketbase}"
API_DOMAIN="${API_DOMAIN:-}"

if [[ -z "$API_DOMAIN" ]]; then
  echo "!! Set API_DOMAIN first, e.g.  sudo API_DOMAIN=api.your-domain.com bash install.sh"
  exit 1
fi

# DNS preflight: Caddy can't get a TLS cert until api.<domain> points here.
resolved="$(getent hosts "$API_DOMAIN" | awk '{print $1}' | head -n1 || true)"
myip="$(curl -4 -s https://api.ipify.org || true)"
if [[ -z "$resolved" ]]; then
  echo "!! Warning: $API_DOMAIN does not resolve yet. Add an A record -> this server's IP"
  echo "   and wait for it to propagate, or HTTPS issuance will fail."
  read -r -p "   Continue anyway? [y/N] " go; [[ "$go" =~ ^[Yy]$ ]] || exit 1
elif [[ -n "$myip" && "$resolved" != "$myip" ]]; then
  echo "!! Warning: $API_DOMAIN -> $resolved, but this server looks like $myip."
  echo "   If that's wrong, Caddy won't be able to issue a certificate."
  read -r -p "   Continue anyway? [y/N] " go; [[ "$go" =~ ^[Yy]$ ]] || exit 1
fi

arch="$(uname -m)"
case "$arch" in
  x86_64)  PB_ARCH="amd64" ;;
  aarch64|arm64) PB_ARCH="arm64" ;;
  *) echo "Unsupported arch: $arch"; exit 1 ;;
esac

echo ">> Installing dependencies (unzip, curl, caddy)…"
apt-get update -y
apt-get install -y unzip curl debian-keyring debian-archive-keyring apt-transport-https
if ! command -v caddy >/dev/null 2>&1; then
  curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/gpg.key' \
    | gpg --dearmor -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
  curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt' \
    | tee /etc/apt/sources.list.d/caddy-stable.list >/dev/null
  apt-get update -y
  apt-get install -y caddy
fi

echo ">> Creating service user and directory…"
id -u "$PB_USER" >/dev/null 2>&1 || useradd --system --home "$PB_DIR" --shell /usr/sbin/nologin "$PB_USER"
mkdir -p "$PB_DIR"

echo ">> Downloading PocketBase v${PB_VERSION} (${PB_ARCH})…"
tmp="$(mktemp -d)"
curl -L -o "$tmp/pb.zip" \
  "https://github.com/pocketbase/pocketbase/releases/download/v${PB_VERSION}/pocketbase_${PB_VERSION}_linux_${PB_ARCH}.zip"
unzip -o "$tmp/pb.zip" -d "$PB_DIR" pocketbase
chmod +x "$PB_DIR/pocketbase"
chown -R "$PB_USER:$PB_USER" "$PB_DIR"
rm -rf "$tmp"

echo ">> Installing systemd service…"
sed "s#__PB_DIR__#$PB_DIR#g; s#__PB_USER__#$PB_USER#g" \
  "$(dirname "$0")/pocketbase.service" > /etc/systemd/system/pocketbase.service
systemctl daemon-reload
systemctl enable --now pocketbase

echo ">> Configuring Caddy for https://${API_DOMAIN} …"
sed "s#__API_DOMAIN__#$API_DOMAIN#g" \
  "$(dirname "$0")/Caddyfile" > /etc/caddy/Caddyfile
systemctl reload caddy || systemctl restart caddy

echo
echo "============================================================"
echo " PocketBase is up behind https://${API_DOMAIN}"
echo " 1) Open  https://${API_DOMAIN}/_/  and create the admin account."
echo " 2) Create the 'progress' and 'certificates' collections"
echo "    (see server/README.md for exact fields + API rules)."
echo " 3) Settings > enable Google/GitHub OAuth providers."
echo " 4) Put  https://${API_DOMAIN}  into assets/js/academy/config.js"
echo "    (API_URL), commit, and push the blog."
echo "============================================================"
