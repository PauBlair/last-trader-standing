import json, urllib.request, urllib.parse
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

BASE=Path(__file__).parent
SYMBOLS=["SPY","QQQ","IWM","DIA","EFA","TLT","GLD","XLE"]
(BASE/"data").mkdir(exist_ok=True)
frames={}
for sym in SYMBOLS:
    url=f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?" + urllib.parse.urlencode(
        {"period1":1104537600,"period2":1798761600,"interval":"1d",
         "includePrePost":"false","events":"div,splits"})
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req,timeout=30) as r:
        payload=json.load(r)
    (BASE/"data"/f"{sym}.json").write_text(json.dumps(payload))
    result=payload["chart"]["result"][0]
    ts=result["timestamp"]; q=result["indicators"]["quote"][0]
    dates=pd.to_datetime(ts,unit="s",utc=True).tz_convert("America/New_York").date
    df=pd.DataFrame({"date":dates,"open":q["open"],"high":q["high"],"low":q["low"],"close":q["close"]})
    df=df.dropna().drop_duplicates("date").set_index("date").sort_index()
    frames[sym]=df
    print(sym,len(df),df.index.min(),df.index.max())

common=sorted(set.intersection(*[set(df.index) for df in frames.values()]))
print("common",len(common),common[0],common[-1])
rows=[]
for sym,df in frames.items():
    sub=df.loc[common]
    for d,r in sub.iterrows():
        rows.append({"date":d.isoformat(),"symbol":sym,"open":r.open,"high":r.high,"low":r.low,"close":r.close})
out=pd.DataFrame(rows).sort_values(["date","symbol"])
out.to_csv(BASE/"data"/"prices_long.csv",index=False)
assert len(out)==len(common)*8
assert not out.duplicated(["date","symbol"]).any()
assert (out[["open","high","low","close"]]>0).all().all()
assert (out.low<=out[["open","close"]].min(axis=1)+1e-9).all()
assert (out.high+1e-9>=out[["open","close"]].max(axis=1)).all()
info={"source":"Yahoo Finance chart API, period1=2005-01-01, period2=2027-01-01, interval=1d",
      "retrieved_at_utc":datetime.now(timezone.utc).isoformat(),
      "adjustment":"OHLC as returned (split-adjusted; dividends not reinvested)",
      "common_sessions":len(common),"first_date":str(common[0]),"last_date":str(common[-1]),
      "symbols":SYMBOLS}
(BASE/"data"/"data_info.json").write_text(json.dumps(info,indent=2))
print(json.dumps(info,indent=2))
