#!/bin/bash
# Sets up the no-rain PAPER bot on the server. Run as root:
#   bash /home/bot/Kalshi_bot/norain/setup.sh key     step 1: make the backup key and show it
#   bash /home/bot/Kalshi_bot/norain/setup.sh start   step 2: check the backup works, then start the bot
# Safe to run again. It never deletes results.
set -euo pipefail
CODE=/home/bot/Kalshi_bot/norain
DATA=/home/bot/norain-data
KEY=/home/bot/.ssh/norain_key
HOSTS=/home/bot/.ssh/norain_known_hosts
REMOTE=${NORAIN_REMOTE:-git@github.com:wcollins30/Kalshi_bot.git}
BRANCH=norain-data
UNIT=${NORAIN_UNIT:-/etc/systemd/system/norain-bot.service}
SSH="ssh -i $KEY -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=15 -o StrictHostKeyChecking=yes -o UserKnownHostsFile=$HOSTS"

stop() { echo; echo "STOPPED: $1"; exit 1; }
as_bot() { runuser -u bot -- env HOME=/home/bot GIT_SSH_COMMAND="$SSH" GIT_TERMINAL_PROMPT=0 "$@"; }

[ "$(id -u)" = 0 ] || stop "run this as root."
id bot >/dev/null 2>&1 || stop "there is no user called bot."
cd /home/bot

case "${1:-}" in
key)
  install -d -o bot -g bot -m 700 /home/bot/.ssh
  [ -f "$KEY" ] || as_bot ssh-keygen -q -t ed25519 -N "" -C norain-bot -f "$KEY"
  # GitHub's published server key (docs.github.com, "GitHub's SSH key fingerprints")
  echo "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl" > "$HOSTS"
  chown bot:bot "$HOSTS"
  echo; echo "KEY READY. Copy the one line below (it is the public half, safe to share):"; echo
  cat "$KEY.pub"; echo
  ;;
start)
  [ -f "$KEY" ] || stop "no backup key yet. Run this script with the word key first."
  [ -f "$CODE/norain_bot.py" ] || stop "the bot's code is not in $CODE."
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
  as_bot git -C "$DATA" config user.name norain-bot
  as_bot git -C "$DATA" config user.email norain-bot@users.noreply.github.com
  as_bot git -C "$DATA" push -q --dry-run origin "HEAD:refs/heads/$BRANCH" 2>/dev/null || {
    # a brand-new folder has nothing to push yet, so make the first save now; this also proves write access
    as_bot git -C "$DATA" commit -q --allow-empty -m "Start of no-rain paper results [skip ci]"
    as_bot git -C "$DATA" push -q origin "HEAD:refs/heads/$BRANCH" || stop "GitHub refused the backup. Was 'Allow write access' ticked?"
  }
  echo "Backup to GitHub works."
  cat > "$UNIT" <<U
[Unit]
Description=Kalshi no-rain PAPER bot
Wants=network-online.target
After=network-online.target
StartLimitIntervalSec=0

[Service]
User=bot
Environment=NORAIN_DATA=$DATA NORAIN_BACKUP=1
ExecStart=/usr/bin/python3 -B $CODE/norain_bot.py
Restart=always
RestartSec=15
WatchdogSec=600
NotifyAccess=main
NoNewPrivileges=yes
PrivateTmp=yes

[Install]
WantedBy=multi-user.target
U
  systemctl daemon-reload
  systemctl enable -q norain-bot
  systemctl restart norain-bot
  sleep 20
  systemctl is-active -q norain-bot || stop "the bot did not stay running. Show Claude: journalctl -u norain-bot -n 30 --no-pager"
  echo "BOT IS RUNNING. Its latest messages:"; echo
  journalctl -u norain-bot -n 6 --no-pager -o cat
  ;;
*) stop "add the word key or start after the script name." ;;
esac
