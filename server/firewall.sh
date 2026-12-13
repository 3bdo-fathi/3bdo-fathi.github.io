#!/usr/bin/env bash
# ===========================================================================
# 0x3bdo Academy — firewall (ufw) for the API server
# Opens ONLY what the API host needs: SSH + HTTP + HTTPS.
# PocketBase itself (127.0.0.1:8090) stays private — never exposed directly;
# only Caddy (443) talks to it.
#
# Run as root:   sudo bash server/firewall.sh
# Override SSH port if yours isn't 22:  sudo SSH_PORT=2222 bash server/firewall.sh
# ===========================================================================
set -euo pipefail

SSH_PORT="${SSH_PORT:-22}"

if ! command -v ufw >/dev/null 2>&1; then
  echo ">> Installing ufw…"
  apt-get update -y && apt-get install -y ufw
fi

echo ">> Default policy: deny incoming, allow outgoing…"
ufw default deny incoming
ufw default allow outgoing

echo ">> Allowing SSH (${SSH_PORT}/tcp) — rate-limited to slow brute force…"
ufw limit "${SSH_PORT}/tcp" comment "SSH"

echo ">> Allowing HTTP (80) + HTTPS (443) for Caddy / Let's Encrypt…"
ufw allow 80/tcp  comment "HTTP (ACME + redirect)"
ufw allow 443/tcp comment "HTTPS (Academy API)"

# NOTE: we deliberately do NOT open 8090 — PocketBase listens on localhost only.

echo ">> Enabling firewall…"
ufw --force enable
echo
ufw status verbose
echo
echo ">> Firewall active. SSH on port ${SSH_PORT} is allowed — keep this session"
echo "   open and test a new SSH login before closing it, just in case."
