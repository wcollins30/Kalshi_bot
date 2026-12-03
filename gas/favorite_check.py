"""Gas favorite-bias check: buy the favorite (70-98c / 90-98c) when the spread is <=5c, day before. Paper only."""
import sys, datetime as dt, random, collections
import os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,"..","backtest"))
import analyze as A, weather_backtest as wb
from zoneinfo import ZoneInfo
ET=ZoneInfo("America/New_York")
vals, quotes = A.load()
def bets(h, lo, hi, maxspread=0.05):
    out=[]
    for (s,date,tk),q in quotes.items():
        D=dt.date.fromisoformat(date)
        ts=int(dt.datetime(D.year,D.month,D.day,h,tzinfo=ET).timestamp())-86400
        c=[r for r in q["rows"] if r[0]<=ts and ts-r[0]<=7200 and r[1] is not None and r[2] is not None]
        if not c: continue
        _,bid,ask,vol=c[-1]
        if ask-bid>maxspread: continue
        for price,won in ((ask,q["result"]=="yes"),(round(1-bid,4),q["result"]=="no")):
            if lo<=price<=hi:
                n=max(int(10//price),1); fee=wb.taker_fee(n,price,0.07)
                out.append(dict(s=s,date=date,won=won,price=price,pnl=n*((1-price) if won else -price)-fee,cost=n*price+fee))
    return out
def rep(xs,label):
    if not xs: print(label,"none"); return
    pnl=sum(x["pnl"] for x in xs); cost=sum(x["cost"] for x in xs)
    byd=collections.defaultdict(float)
    for x in xs: byd[x["date"]]+=x["pnl"]
    days=list(byd.values()); random.seed(1)
    bs=sorted(sum(random.choice(days) for _ in days) for _ in range(3000))
    print(f"{label}: {len(xs)} bets over {len(days)} days, win {sum(x['won'] for x in xs)/len(xs):.1%}, avg price {sum(x['price'] for x in xs)/len(xs)*100:.1f}c, P&L ${pnl:,.0f} ({pnl/cost*100:+.1f}%), losing days {sum(d<0 for d in days)}/{len(days)}; day-bootstrap 5th pct ${bs[150]:,.0f}, chance of loss {sum(b<0 for b in bs)/30:.0f}%")
for h in (12,17,21):
  for lo,hi in ((0.70,0.98),(0.90,0.98)):
    xs=bets(h,lo,hi)
    print(f"\n=== {h}:00 ET, favorites {lo*100:.0f}-{hi*100:.0f}c, spread<=5c")
    rep(xs,"all")
    xs.sort(key=lambda x:x["date"]); m=len(xs)//2
    rep(xs[:m],f"first half ({xs[0]['date']}..)"); rep(xs[m:],f"second half ({xs[m]['date']}..)")
    rep([x for x in xs if x["s"]=="KXAAAGASD"],"national"); rep([x for x in xs if x["s"]!="KXAAAGASD"],"states")
