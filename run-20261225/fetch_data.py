import json, urllib.request, urllib.parse
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
SYMBOLS = ["SPY","QQQ","IWM","DIA","EFA","TLT","GLD","XLE"]
(BASE/"data").mkdir(exist_ok=True)
frames = {}
meta = {}
for sym in SYMBOLS:
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?" + urllib.parse.urlencode(
        {"range":"6y","interval":"1d","includePrePost":"false","events":"div,splits"})
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    (BASE/"data"/f"{sym}.json").write_text(json.dumps(payload))
    result = payload["chart"]["result"][0]
    meta[sym] = {k: result["meta"].get(k) for k in
                 ["symbol","exchangeName","instrumentType","currency","timezone","gmtoffset"]}
    ts = result["timestamp"]
    q = result["indicators"]["quote"][0]
    # Exchange-local date: timestamps are session starts in exchange tz (America/New_York).
    dates = pd.to_datetime(ts, unit="s", utc=True).tz_convert("America/New_York").date
    df = pd.DataFrame({"date": dates, "open": q["open"], "high": q["high"],
                       "low": q["low"], "close": q["close"]})
    df = df.dropna().drop_duplicates("date").set_index("date").sort_index()
    frames[sym] = df
    print(sym, len(df), df.index.min(), df.index.max())

common = sorted(set.intersection(*[set(df.index) for df in frames.values()]))
print("common sessions:", len(common), common[0], common[-1])
selected = common[-1200:]
rows = []
for sym, df in frames.items():
    sub = df.loc[selected]
    assert len(sub) == 1200
    for d, r in sub.iterrows():
        rows.append({"date": d.isoformat(), "symbol": sym, "open": r.open,
                     "high": r.high, "low": r.low, "close": r.close})
out = pd.DataFrame(rows).sort_values(["date","symbol"])
out.to_csv(BASE/"data"/"prices.csv", index=False)

# Validation
assert len(out) == 9600
assert not out.duplicated(["date","symbol"]).any()
assert (out[["open","high","low","close"]] > 0).all().all()
assert (out.low <= out[["open","close"]].min(axis=1) + 1e-9).all()
assert (out.high + 1e-9 >= out[["open","close"]].max(axis=1)).all()
assert out.groupby("date").size().eq(8).all()
info = {
    "source": "Yahoo Finance chart API (query1.finance.yahoo.com/v8/finance/chart), range=6y, interval=1d",
    "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
    "adjustment": "OHLC as returned by Yahoo chart API (split-adjusted; dividends not reinvested in OHLC)",
    "sessions": 1200, "first_date": str(selected[0]), "last_date": str(selected[-1]),
    "symbols": SYMBOLS, "meta": meta,
    "windows": {
        "warmup_sessions_1_200": [str(selected[0]), str(selected[199])],
        "qualification_sessions_201_900": [str(selected[200]), str(selected[899])],
        "holdout_sessions_901_1200": [str(selected[900]), str(selected[1199])],
    },
}
(BASE/"data"/"data_info.json").write_text(json.dumps(info, indent=2))
print(json.dumps(info["windows"], indent=2))
print("OK prices.csv", len(out))
