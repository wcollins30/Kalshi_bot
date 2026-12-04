"""Archive Carbon Arc's free public data (the source behind Kalshi's credit card spend, point-of-sale, app download,
foot traffic and ad spend markets). The feed only shows the current month's day-by-day path, so we save it every few
hours to build the history needed to test "where will the month finish?" models.

Writes (scanner/carbonarc/):
  mtd_<YYYY-MM>.csv  every entity's month-to-date path (overwritten each run, so the last save of a month is its full path)
  snapshots.csv      one row per entity per run: latest month-to-date value and how many days are counted
  hist.csv           every entity's monthly history (year-over-year index and share), overwritten each run
  prisms.csv         prism id, title, category, entities, lock dates"""
import csv, datetime as dt, os
import requests

URL = "https://www.carbonarc.ai/v2/public-prisms"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "carbonarc")


def main():
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes")
    j = requests.get(URL, timeout=90, headers={"User-Agent": "kalshi-paper-bot research"}).json()
    os.makedirs(OUT, exist_ok=True)
    mtd, snaps, hist, prisms = {}, [], [], []
    for p in j.get("prisms", []):
        dc = p.get("day_counter") or {}
        base = dict(prism_id=p.get("prism_id"), title=p.get("title"), category=p.get("category"), cut=p.get("cut_title") or "")
        prisms.append(dict(base, question=(p.get("question") or "")[:200], entities="; ".join(e.get("entity_name", "") for e in p.get("entities") or []),
                           month=dc.get("month"), days_counted=dc.get("days_counted"), days_in_month=dc.get("days_in_month"),
                           counted_through=dc.get("counted_through"), month_locks_at=dc.get("month_locks_at"), lag_days=dc.get("lag_days"),
                           data_through=p.get("data_through"), window_start=(p.get("window") or {}).get("start"), window_end=(p.get("window") or {}).get("end")))
        for e in p.get("entities") or []:
            name = e.get("entity_name")
            for kind in ("yoy", "share"):
                pts = [x for x in e.get(f"mtd_{kind}") or [] if x.get("value") is not None]
                for x in pts:
                    mtd.setdefault(x["date"][:7], {})[(base["prism_id"], name, kind, x["date"])] = x["value"]
                if pts:
                    snaps.append(dict(snapshot=now, **base, entity=name, kind=kind, month=dc.get("month"), days_counted=dc.get("days_counted"),
                                      days_in_month=dc.get("days_in_month"), counted_through=dc.get("counted_through"),
                                      last_date=pts[-1]["date"], mtd_value=pts[-1]["value"], n_points=len(pts)))
                for x in e.get(f"hist_{kind}") or []:
                    hist.append(dict(**base, entity=name, kind=kind, month=x.get("month"), value=x.get("value")))
    for month, vals in mtd.items():
        with open(os.path.join(OUT, f"mtd_{month}.csv"), "w", newline="") as fh:
            w = csv.writer(fh); w.writerow(["prism_id", "entity", "kind", "date", "value"])
            for (pid, name, kind, date), v in sorted(vals.items(), key=lambda t: (t[0][0], t[0][1], t[0][2], t[0][3])): w.writerow([pid, name, kind, date, v])
    path = os.path.join(OUT, "snapshots.csv"); new = not os.path.exists(path)
    with open(path, "a", newline="") as fh:
        if snaps:
            w = csv.DictWriter(fh, fieldnames=list(snaps[0]))
            if new: w.writeheader()
            w.writerows(snaps)
    for name, rows in (("hist.csv", hist), ("prisms.csv", prisms)):
        with open(os.path.join(OUT, name), "w", newline="") as fh:
            if rows:
                w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"carbonarc: {len(prisms)} prisms, {len(snaps)} entity series, months in mtd: {sorted(mtd)}")


if __name__ == "__main__":
    main()
