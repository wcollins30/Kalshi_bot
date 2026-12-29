#!/bin/bash
# Starts the 15-minute Bitcoin PAPER bot on the server, next to the no-rain bot. Run as root:
#   bash /home/bot/Kalshi_bot/btc15/setup.sh start
# Uses the backup key the no-rain setup already made.
# Safe to run again. It never deletes results.
set -euo pipefail
CODE=/home/bot/Kalshi_bot/btc15
DATA=/home/bot/btc15-data
KEY=/home/bot/.ssh/norain_key
HOSTS=/home/bot/.ssh/norain_known_hosts
REMOTE=${BTC15_REMOTE:-git@github.com:wcollins30/Kalshi_bot.git}
BRANCH=btc15-data
UNIT=${BTC15_UNIT:-/etc/systemd/system/btc15-bot.service}
SSH="ssh -i $KEY -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=15 -o StrictHostKeyChecking=yes -o UserKnownHostsFile=$HOSTS"

stop() { echo; echo "STOPPED: $1"; exit 1; }
as_bot() { runuser -u bot -- env HOME=/home/bot GIT_SSH_COMMAND="$SSH" GIT_TERMINAL_PROMPT=0 "$@"; }

[ "$(id -u)" = 0 ] || stop "run this as root."
id bot >/dev/null 2>&1 || stop "there is no user called bot."
cd /home/bot

case "${1:-}" in
start)
  [ -f "$KEY" ] || stop "no backup key yet. Set up the no-rain bot first."
  [ -f "$CODE/btc15_bot.py" ] || stop "the bot's code is not in $CODE."
  heads=$(as_bot git ls-remote --heads "$REMOTE" "$BRANCH") || stop "GitHub did not accept the key. Check that it was added to the repo."
  if [ ! -d "$DATA/.git" ]; then
    [ ! -e "$DATA" ] || stop "$DATA exists but is not a git folder. Nothing was changed."
    if [ -n "$heads" ]; then
      as_bot git clone -q --single-branch -b "$BRANCH" "$REMOTE" "$DATA"; echo "Restored earlier results from GitHub."
    else
      as_bot git init -q "$DATA"; as_bot git -C "$DATA" symbolic-ref HEAD "refs/heads/$BRANCH"
      as_bot git -C "$DATA" remote add origin "$REMOTE"
    fi
  fi
  as_bot git -C "$DATA" config core.sshCommand "$SSH"
  as_bot git -C "$DATA" config user.name btc15-bot
  as_bot git -C "$DATA" config user.email btc15-bot@users.noreply.github.com
  as_bot git -C "$DATA" push -q --dry-run origin "HEAD:refs/heads/$BRANCH" 2>/dev/null || {
    # a brand-new folder has nothing to push yet, so make the first save now; this also proves write access
    as_bot git -C "$DATA" commit -q --allow-empty -m "Start of bitcoin model paper results [skip ci]"
    as_bot git -C "$DATA" push -q origin "HEAD:refs/heads/$BRANCH" || stop "GitHub refused the backup. Was 'Allow write access' ticked?"
  }
  echo "Backup to GitHub works."
  cat > "$UNIT" <<U
[Unit]
Description=Kalshi 15-minute Bitcoin PAPER bot
Wants=network-online.target
After=network-online.target
StartLimitIntervalSec=0

[Service]
User=bot
Environment=BTC15_DATA=$DATA BTC15_BACKUP=1
ExecStart=/usr/bin/python3 -B $CODE/btc15_bot.py
Restart=always
RestartSec=15
WatchdogSec=300
Nice=5
NotifyAccess=main
NoNewPrivileges=yes
PrivateTmp=yes

[Install]
WantedBy=multi-user.target
U
  printf '#!/bin/sh\nexec /usr/bin/python3 -B %s/watch.py "$@"\n' "$CODE" > "${BTC15_CMD:-/usr/local/bin/btc}"
  chmod 755 "${BTC15_CMD:-/usr/local/bin/btc}"      # type btc to open the live screen
  systemctl daemon-reload
  systemctl enable -q btc15-bot
  systemctl restart btc15-bot
  sleep 40
  systemctl is-active -q btc15-bot || stop "the bot did not stay running. Show Claude: journalctl -u btc15-bot -n 30 --no-pager"
  echo "BOT IS RUNNING. Its latest messages:"; echo
  journalctl -u btc15-bot -n 6 --no-pager -o cat
  ;;
*) stop "add the word start after the script name." ;;
esac
