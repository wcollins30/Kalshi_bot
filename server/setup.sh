#!/bin/bash
# Links the server to GitHub: automatic updates and health reports. Run once, as root:
#   bash /home/bot/Kalshi_bot/server/setup.sh
# To turn it off later:  systemctl disable --now kalshi-link.timer
set -euo pipefail
stop() { echo; echo "STOPPED: $1"; exit 1; }
[ "$(id -u)" = 0 ] || stop "run this as root."
[ -f /home/bot/.ssh/norain_key ] || stop "no backup key yet. Set up the no-rain bot first."
install -d -m 755 /usr/local/lib/kalshi-link /var/lib/kalshi-link
install -m 644 -o root -g root "$(dirname "$0")/link.py" /usr/local/lib/kalshi-link/link.py   # root's own copy; GitHub can't change it
cat > /etc/systemd/system/kalshi-link.service <<U
[Unit]
Description=Kalshi bots: get updates from GitHub, post health
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
ExecStart=/usr/bin/python3 -B /usr/local/lib/kalshi-link/link.py
TimeoutStartSec=900
Nice=5
U
cat > /etc/systemd/system/kalshi-link.timer <<U
[Unit]
Description=Every 3 minutes: Kalshi bots GitHub link

[Timer]
OnBootSec=2min
OnUnitInactiveSec=3min

[Install]
WantedBy=timers.target
U
for word in bots btc; do
  printf '#!/bin/sh\nexec /usr/bin/python3 -B /home/bot/Kalshi_bot/btc15/watch.py "$@"\n' > /usr/local/bin/$word; chmod 755 /usr/local/bin/$word
done                                              # type bots (or btc) to open the dashboard
systemctl daemon-reload
echo "Checking the link. This can take a minute or two..."
python3 -B /usr/local/lib/kalshi-link/link.py once || stop "the link is not working yet. Paste this whole screen to Claude."
systemctl enable -q --now kalshi-link.timer
echo "DONE. Updates and health reports are on. Type  bots  to open the dashboard."
