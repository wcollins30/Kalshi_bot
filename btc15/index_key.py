"""Saves a READ-ONLY Kalshi key on this server and checks it. On the server type:
    runuser -u bot -- python3 -B /home/bot/Kalshi_bot/btc15/index_key.py
The key is written to /home/bot/.kalshi, readable only by the user "bot". It is never sent to GitHub or shown again.
A key that can trade is refused and not kept."""
import os, shutil, sys, tempfile, time
from urllib.parse import urlsplit
import index_bot as I


def main():
    print("Paste the Key ID, then press Enter:"); kid = input().strip()
    if not 20 <= len(kid) <= 60 or not all(c.isalnum() or c == "-" for c in kid): sys.exit("STOPPED: that does not look like a Key ID. Nothing was saved. Run it again.")
    print("Now paste the whole private key, from -----BEGIN to END-----, then press Enter:"); lines = []
    for line in sys.stdin:
        lines.append(line.strip())
        if "-----END" in line: break
    pem = "\n".join(l for l in lines if l) + "\n"
    print("\033[H\033[2J\033[3J", end="")                                               # clear the key off the screen
    if not pem.startswith("-----BEGIN") or "-----END" not in pem: sys.exit("STOPPED: the private key looks incomplete. Nothing was saved. Run it again.")
    os.umask(0o077); tmp = tempfile.mkdtemp()
    try:
        open(os.path.join(tmp, "private.pem"), "w").write(pem); print("1. Asking Kalshi what this key may do...")
        try: ok = I.can_only_read(tmp, kid)
        except Exception as ex: sys.exit(f"STOPPED: {ex}. Nothing was saved.")
        if not ok: sys.exit("STOPPED: this key is allowed to trade. Nothing was saved. Delete it on Kalshi and make a read-only one.")
        print("   Read-only. Good.\n2. Listening to the official index for 10 seconds...")
        ws = I.Socket(I.WS_URL, I.sign("GET", urlsplit(I.WS_URL).path, tmp, kid)); ws.send(dict(id=1, cmd="subscribe", params=dict(channels=["cfbenchmarks_value_5hz"], index_ids=list(I.BY_INDEX))))
        seen, trouble, end = {}, "", time.time() + 10
        while time.time() < end:
            for x in ws.poll(0.5):
                m = x.get("msg") or {}
                if x.get("type") == "cfbenchmarks_value_5hz": seen[I.BY_INDEX.get(m["index_id"])] = m["value_usd"]
                elif x.get("type") == "error": trouble = f"code {m.get('code')} {m.get('msg')}"
        ws.close()
        for c in I.COINS: print(f"   {c}: {float(seen[c]):,.2f}" if c in seen else f"   {c}: nothing arrived")
        if not seen: sys.exit(f"STOPPED: the key works but no index prices came. {trouble} Nothing was saved. Tell Claude.")
        os.makedirs(I.KEYS, exist_ok=True); os.chmod(I.KEYS, 0o700)
        open(os.path.join(I.KEYS, "key_id"), "w").write(kid + "\n"); shutil.copyfile(os.path.join(tmp, "private.pem"), os.path.join(I.KEYS, "private.pem"))
        print("DONE. The key is saved on this server only. The new bot will connect within a minute.")
    except (OSError, RuntimeError) as ex: sys.exit(f"STOPPED: {type(ex).__name__} {ex}. Nothing was saved. Tell Claude.")
    finally: shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
