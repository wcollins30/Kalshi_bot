"""Links the server to GitHub. Runs every 3 minutes as a root-owned copy in /usr/local/lib/kalshi-link.

1. Updates: if norain/, btc15/ or server/bots.txt changed on the main branch, check the new code, swap it in, restart
   only the bots that use it, watch them for 45 seconds, and put the old code back if one doesn't stay up.
2. New bots: starts any bot listed in server/bots.txt, always as the limited user "bot".
3. Health: every 15 minutes, posts a short report to the branch server-health (public: no addresses, no keys).

This file itself never updates from GitHub, and nothing from GitHub is ever run as root."""
import fcntl, json, os, re, shutil, subprocess, sys, time

HOME = os.environ.get("LINK_HOME", "/home/bot"); LIVE = f"{HOME}/Kalshi_bot"; SYNC = f"{HOME}/link"; HEALTH = f"{HOME}/server-health"
STATE = os.environ.get("LINK_STATE", "/var/lib/kalshi-link/state.json"); UNITS = os.environ.get("LINK_UNITS", "/etc/systemd/system")
CODE_URL = os.environ.get("LINK_CODE", "https://github.com/wcollins30/Kalshi_bot.git")
PUSH_URL = os.environ.get("LINK_PUSH", "git@github.com:wcollins30/Kalshi_bot.git")
WAIT = int(os.environ.get("LINK_WAIT", "45"))
SSH = (f"ssh -i {HOME}/.ssh/norain_key -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=15 -o StrictHostKeyChecking=yes "
       f"-o UserKnownHostsFile={HOME}/.ssh/norain_known_hosts")
BUILT_IN = {"norain-bot": "norain", "btc15-bot": "btc15"}
BOT_LINE = re.compile(r"^([a-z][a-z0-9]{1,15}) +([a-z0-9]{1,20}/[a-z0-9_]{1,30}\.py)(?: +([A-Za-z0-9]{1,12}))?$")
ADDRESS = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b|\b(?:[0-9a-fA-F]{1,4}:){3,}[0-9a-fA-F:]*")


def run(*a, check=True, timeout=240, **k):
    r = subprocess.run(a, capture_output=True, text=True, timeout=timeout, **k)
    if check and r.returncode: raise RuntimeError(f"{' '.join(a[:9])[-140:]}: {r.stderr.strip()[-300:]}")
    return r.stdout.strip() if check else r


def bot(*a, check=True):
    """Everything inside the bot's home folder is done as the limited user, never as root."""
    return run("runuser", "-u", "bot", "--", "env", f"HOME={HOME}", "GIT_TERMINAL_PROMPT=0", f"GIT_SSH_COMMAND={SSH}", *a, check=check, cwd="/")


def git(where, *a, check=True): return bot("git", "-C", where, *a, check=check)
def service(name, what): return run("systemctl", "show", name, "-p", what, "--value", check=False).stdout.strip()


def load():
    try: return json.load(open(STATE))
    except (OSError, ValueError): return {}


def store(s):
    with open(STATE + ".tmp", "w") as fh: json.dump(s, fh)
    os.replace(STATE + ".tmp", STATE)


def wanted(folder):
    """{service: (script, setting)} from server/bots.txt. Lines that don't fit the strict format are ignored."""
    out = {}
    try: lines = open(f"{folder}/server/bots.txt").read(20000).splitlines()
    except OSError: return out
    for l in lines:
        m = BOT_LINE.match(l.strip())
        if m and f"{m[1]}-bot" not in BUILT_IN and len(out) < 10: out[f"{m[1]}-bot"] = (m[2], m[3] or "")
    return out


# ---------------------------------------------------------------- updates

def update(s):
    if not os.path.isdir(f"{SYNC}/.git"):
        bot("git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", "-b", "main", CODE_URL, SYNC)
    git(SYNC, "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", "main")
    trees = git(SYNC, "ls-tree", "FETCH_HEAD", "norain", "btc15", "server/bots.txt")   # changes only when the bots' code does
    if trees == s.get("seen"): return
    new, old = f"{SYNC}/new", f"{SYNC}/old"; version = git(SYNC, "rev-parse", "--short", "FETCH_HEAD")
    bot("rm", "-rf", new); bot("mkdir", new)
    # checkout fetches only these files; "git archive" would download the whole project (about 100 MB) every time
    bot("git", "-C", SYNC, f"--work-tree={new}", "checkout", "-q", "-f", "FETCH_HEAD", "--", "norain", "btc15", "server/bots.txt")
    s["seen"] = trees                                                                  # whatever happens next, try each version once
    changed = [f for f in bot("bash", "-c", f"cd {new} && find . -type f").replace("./", "").split() if not same(f"{new}/{f}", f"{LIVE}/{f}")]
    if not changed: s["version"] = version; s["note"] = "Up to date."; return
    bad = bot("python3", "-B", "-c", "import sys\nfor f in sys.argv[1:]: compile(open(f).read(), f, 'exec')", *(f"{new}/{f}" for f in changed if f.endswith(".py")), check=False)
    if bad.returncode: s["note"] = f"REFUSED update {version}: the code has an error. Old version still running. " + bad.stderr.strip().splitlines()[-1][:150]; return
    folders = {f.split("/")[0] for f in changed if f.endswith(".py") and not f.endswith("watch.py")}     # the screen needs no restart
    hit = [n for n, d in BUILT_IN.items() if d in folders] + [n for n, (p, _) in wanted(LIVE).items() if p.split("/")[0] in folders]
    hit = [n for n in hit if os.path.exists(f"{UNITS}/{n}.service")]
    bot("rm", "-rf", old); bot("mkdir", "-p", old, f"{LIVE}/server")
    bot("cp", "-r", f"{LIVE}/norain", f"{LIVE}/btc15", old)
    swap = lambda a: bot("bash", "-c", f"cd {a} && for f in $(find . -type f -not -path '*/__pycache__/*'); do cp $f {LIVE}/$f.incoming && mv -f {LIVE}/$f.incoming {LIVE}/$f; done")
    swap(new); broken = restart(hit)
    if broken:
        swap(old); again = restart(hit)
        s["note"] = f"UNDID update {version}: {', '.join(broken)} did not stay up. " + (f"STILL DOWN: {', '.join(again)}." if again else "The old version is running again.")
    else: s["version"] = version; s["note"] = f"Installed {version}: {', '.join(changed)[:200]}. Restarted: {', '.join(hit) or 'nothing'}."
    s["note_time"] = time.time()


def same(a, b):
    try: return open(a, "rb").read() == open(b, "rb").read()
    except OSError: return False


def restart(names):
    """Restart, then return the ones that didn't stay up."""
    if not names: return []
    for n in names: run("systemctl", "restart", n, check=False)
    before = {n: service(n, "NRestarts") for n in names}; time.sleep(WAIT)
    return [n for n in names if service(n, "ActiveState") != "active" or service(n, "NRestarts") != before[n]]


# ---------------------------------------------------------------- extra bots

UNIT = """[Unit]
Description=Kalshi PAPER bot {name} (from server/bots.txt)
Wants=network-online.target
After=network-online.target
StartLimitIntervalSec=0

[Service]
User=bot
Environment=BOT_NAME={short} BOT_SETTING={setting} BOT_DATA={data} BOT_BRANCH={short}-data BOT_BACKUP=1
ExecStart=/usr/bin/python3 -B {live}/{script}
Restart=always
RestartSec=15
WatchdogSec=300
Nice=5
NotifyAccess=main
NoNewPrivileges=yes
PrivateTmp=yes

[Install]
WantedBy=multi-user.target
"""


def extra_bots(s):
    want = wanted(LIVE); mine = set(s.get("extra", []))
    for name, (script, setting) in want.items():
        short = name[:-4]; data = f"{HOME}/{short}-data"
        text = UNIT.format(name=name, short=short, setting=setting, data=data, live=LIVE, script=script); path = f"{UNITS}/{name}.service"
        if not os.path.exists(f"{LIVE}/{script}") or (os.path.exists(path) and name not in mine): continue
        if os.path.exists(path) and open(path).read() == text: continue
        data_folder(data, f"{short}-data")
        with open(path, "w") as fh: fh.write(text)
        run("systemctl", "daemon-reload"); run("systemctl", "enable", "-q", name); run("systemctl", "restart", name)
        mine.add(name); s["note"] = f"Started {name}."; s["note_time"] = time.time()
    for name in mine - set(want):                                   # taken off the list: stop it, keep all its results
        run("systemctl", "disable", "-q", "--now", name, check=False)
        if os.path.exists(f"{UNITS}/{name}.service"): os.remove(f"{UNITS}/{name}.service")
        run("systemctl", "daemon-reload"); mine.discard(name); s["note"] = f"Stopped {name}. Its results are kept."; s["note_time"] = time.time()
    s["extra"] = sorted(mine)


def data_folder(path, branch):
    """A small git folder on its own branch; earlier results are restored if GitHub has them."""
    if os.path.isdir(f"{path}/.git"): return
    if bot("git", "ls-remote", "--heads", PUSH_URL, branch): bot("git", "clone", "-q", "--single-branch", "-b", branch, PUSH_URL, path)
    else:
        bot("git", "init", "-q", path); git(path, "symbolic-ref", "HEAD", f"refs/heads/{branch}"); git(path, "remote", "add", "origin", PUSH_URL)
    for k, v in (("core.sshCommand", SSH), ("user.name", "server"), ("user.email", "server@users.noreply.github.com")): git(path, "config", k, v)


# ---------------------------------------------------------------- health report

def health(s):
    now = time.time()
    urgent = s.get("note") != s.get("posted_note")
    if not urgent and now - s.get("posted", 0) < 880: return
    data_folder(HEALTH, "server-health")
    mem = {l.split(":")[0]: int(l.split()[1]) // 1024 for l in open("/proc/meminfo")}; d = shutil.disk_usage("/"); up = float(open("/proc/uptime").read().split()[0])
    stamp = lambda t: time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(t))
    L = ["# Server health", "", f"Written {stamp(now)}. Up {up / 86400:.1f} days. Load {os.getloadavg()[1]:.2f}.",
         f"Memory free {mem['MemAvailable']} of {mem['MemTotal']} MB. Disk free {d.free / 1e9:.1f} of {d.total / 1e9:.1f} GB.",
         f"Code version {s.get('version', 'as first installed')}. Last update news" + (f" ({stamp(s['note_time'])})" if s.get("note_time") else "") + f": {s.get('note', 'none')}"]
    for n in [*BUILT_IN, *s.get("extra", [])]:
        if not os.path.exists(f"{UNITS}/{n}.service"): continue
        lines = run("journalctl", "-u", n, "-n", "25", "--no-pager", "-o", "short-iso", check=False).stdout.splitlines()
        lines = [re.sub(r"^(\S+) \S+ [^:]+: ", r"\1  ", x)[:400] for x in lines]
        L += ["", f"## {n}: {service(n, 'ActiveState')}", "", f"Restarted by itself {service(n, 'NRestarts')} times. Memory {int(service(n, 'MemoryCurrent') or 0) // 1048576 if service(n, 'MemoryCurrent').isdigit() else '?'} MB.",
              "", "```", *lines, "```"]
    text = ADDRESS.sub("[address]", "\n".join(L)) + "\n"
    bot("python3", "-c", "import sys; open(sys.argv[1], 'w').write(sys.argv[2])", f"{HEALTH}/health.md", text)
    git(HEALTH, "add", "health.md")
    if git(HEALTH, "diff", "--cached", "--quiet", check=False).returncode: git(HEALTH, "commit", "-qm", "Server health [skip ci]")
    git(HEALTH, "push", "-q", "origin", "HEAD:refs/heads/server-health"); s["posted"], s["posted_note"] = now, s.get("note")


def main():
    lock = open(STATE + ".lock", "w")
    try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: return
    s = load(); trouble = 0
    for job in (update, extra_bots, health):                         # one failing never stops the others
        try: job(s)
        except Exception as ex: trouble = 1; print(f"{job.__name__} problem, will retry: {ex}", flush=True); s["trouble"] = f"{job.__name__}: {ex}"[:300]
        store(s)
    if "once" in sys.argv: print(s.get("note", "")); print("GitHub link works." if not trouble else "GitHub link had a problem: " + s["trouble"])
    sys.exit(trouble)


if __name__ == "__main__":
    main()
