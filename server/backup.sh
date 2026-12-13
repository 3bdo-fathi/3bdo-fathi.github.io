#!/usr/bin/env bash
# ===========================================================================
# 0x3bdo Academy — PocketBase backup
# Makes a consistent snapshot of pb_data (SQLite + uploaded files), keeps the
# last N locally, and (optionally) copies it off-server with rclone.
#
# One-time setup (installs a daily cron job at 03:30):
#     sudo bash server/backup.sh --install-cron
#
# Run a backup now (what cron runs):
#     sudo bash server/backup.sh
#
# Off-site copy (optional): set a configured rclone remote, e.g.
#     sudo RCLONE_REMOTE="r2:academy-backups" bash server/backup.sh
# ===========================================================================
set -euo pipefail

PB_DIR="${PB_DIR:-/opt/pocketbase}"
DATA_DIR="${DATA_DIR:-$PB_DIR/pb_data}"
BACKUP_DIR="${BACKUP_DIR:-$PB_DIR/backups}"
KEEP="${KEEP:-14}"                       # how many daily snapshots to keep
RCLONE_REMOTE="${RCLONE_REMOTE:-}"       # e.g. "r2:academy-backups" (optional)

# --- install the daily cron job and exit --------------------------------
if [[ "${1:-}" == "--install-cron" ]]; then
  script="$(readlink -f "$0")"
  line="30 3 * * * root RCLONE_REMOTE='${RCLONE_REMOTE}' bash ${script} >> /var/log/academy-backup.log 2>&1"
  echo "$line" > /etc/cron.d/academy-backup
  chmod 644 /etc/cron.d/academy-backup
  echo ">> Installed /etc/cron.d/academy-backup (daily 03:30):"
  echo "   $line"
  echo ">> Running one backup now to confirm it works…"
  exec bash "$script"
fi

command -v sqlite3 >/dev/null 2>&1 || { apt-get update -y && apt-get install -y sqlite3; }

ts="$(date +%Y%m%d-%H%M)"
work="$(mktemp -d)"
snap="$work/pb_data"
mkdir -p "$snap" "$BACKUP_DIR"

echo ">> Snapshotting SQLite databases (consistent copy)…"
shopt -s nullglob
for db in "$DATA_DIR"/*.db; do
  name="$(basename "$db")"
  sqlite3 "$db" "VACUUM INTO '$snap/$name'"
done

if [[ -d "$DATA_DIR/storage" ]]; then
  echo ">> Copying uploaded files (storage/)…"
  cp -a "$DATA_DIR/storage" "$snap/storage"
fi

archive="$BACKUP_DIR/academy-$ts.tar.gz"
tar -czf "$archive" -C "$work" pb_data
rm -rf "$work"
echo ">> Wrote $archive ($(du -h "$archive" | cut -f1))"

echo ">> Pruning local backups (keeping newest $KEEP)…"
ls -1t "$BACKUP_DIR"/academy-*.tar.gz 2>/dev/null | tail -n +"$((KEEP + 1))" | xargs -r rm -f

if [[ -n "$RCLONE_REMOTE" ]]; then
  if command -v rclone >/dev/null 2>&1; then
    echo ">> Uploading off-site to $RCLONE_REMOTE …"
    rclone copy "$archive" "$RCLONE_REMOTE" && echo ">> Off-site copy done."
  else
    echo "!! rclone not installed — skipping off-site copy. Install it with:"
    echo "   curl https://rclone.org/install.sh | sudo bash   &&   rclone config"
  fi
fi

echo ">> Backup complete: $ts"
