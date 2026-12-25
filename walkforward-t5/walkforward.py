import json, math
from pathlib import Path
import pandas as pd

B=Path(__file__).parent
SYMBOLS=["SPY","QQQ","IWM","DIA","EFA","TLT","GLD","XLE"]
df=pd.read_csv(B/"data"/"prices_long.csv",parse_dates=["date"])
dates=sorted(df.date.unique()); N=len(dates)
px={s:df[df.symbol==s].sort_values("date").reset_index(drop=True) for s in SYMBOLS}
for s in SYMBOLS: assert len(px[s])==N

# Precompute T5 picks for every entry day d>=200 (signal uses t=d-1)
ind={}
for s in SYMBOLS:
    c=px[s].close
    ind[s]=pd.DataFrame({"close":c,"sma20":c.rolling(20).mean(),"sma200":c.rolling(200).mean()})
picks={}
for d in range(200,N):
    t=d-1; scores={}
    for s in SYMBOLS:
        row=ind[s].iloc[t]
        if row.close < 0.97*row.sma20 and row.close > row.sma200:
            scores[s]=1-row.close/row.sma20
    if scores:
        best=max(scores.values())
        picks[d]=sorted(s for s,v in scores.items() if v==best)[0]
    else:
        picks[d]="CASH"

def simulate(start,end,cost_rate):
    cash,pos,trades,equity=100000.0,None,[],[]
    invested_days=0
    for d in range(start,end+1):
        exited=False; held_today=pos is not None
        def do_exit(price,reason):
            nonlocal cash,pos,exited
            proceeds=pos["qty"]*price; exit_cost=proceeds*cost_rate
            cash+=proceeds-exit_cost
            net=(proceeds-exit_cost)-(pos["qty"]*pos["entry_price"]+pos["_entry_cost_raw"])
            trades.append({"symbol":pos["symbol"],"qty":pos["qty"],
                "entry_date":pos["entry_date"],"entry_price":pos["entry_price"],
                "exit_date":str(pd.Timestamp(dates[d]).date()),"exit_price":round(price,6),
                "net":round(net,2),"reason":reason})
            pos=None; exited=True
        if pos is not None:
            bar=px[pos["symbol"]].iloc[d]
            if d>=pos["entry_idx"]+5:
                do_exit(bar.open,"time_exit_open" if bar.open>pos["stop"] else "gap_through_stop")
            elif bar.open<=pos["stop"]:
                do_exit(bar.open,"gap_through_stop")
            elif bar.low<=pos["stop"]:
                do_exit(pos["stop"],"stop")
        if pos is None and not exited and picks[d]!="CASH":
            sym=picks[d]; bar=px[sym].iloc[d]
            qty=math.floor(0.20*cash/(bar.open*(1+cost_rate)))
            if qty>0:
                entry_cost=qty*bar.open*cost_rate
                cash-=qty*bar.open+entry_cost; held_today=True
                pos={"symbol":sym,"qty":qty,"entry_idx":d,
                     "entry_date":str(pd.Timestamp(dates[d]).date()),
                     "entry_price":round(bar.open,6),"_entry_cost_raw":entry_cost,
                     "stop":round(0.96*bar.open,6)}
                if bar.low<=pos["stop"]:
                    do_exit(pos["stop"],"stop_entry_day")
        if pos is not None and d==end:
            do_exit(px[pos["symbol"]].iloc[d].close,"window_end_close")
        if held_today: invested_days+=1
        value=cash+(pos["qty"]*px[pos["symbol"]].iloc[d].close if pos else 0)
        equity.append({"date":str(pd.Timestamp(dates[d]).date()),"equity":round(value,2)})
    eq=pd.DataFrame(equity)
    peak=eq.equity.cummax().clip(lower=100000)
    maxdd=float(((peak-eq.equity)/peak).max())*100
    profit=float(eq.equity.iloc[-1]-100000)
    winners=[t for t in trades if t["net"]>0]
    largest=max(winners,key=lambda t:t["net"]) if winners else None
    return {"final_equity":round(float(eq.equity.iloc[-1]),2),"net_profit":round(profit,2),
            "return_pct":round(profit/1000,4),"trades":len(trades),
            "win_rate_pct":round(len(winners)/len(trades)*100,2) if trades else None,
            "largest_winner_net":round(largest["net"],2) if largest else None,
            "profit_without_largest":round(profit-(largest["net"] if largest else 0),2),
            "max_drawdown_pct":round(maxdd,4),"invested_days":invested_days,
            "ledger":trades,"equity_curve":equity}

def spy_return(start,end):
    s=px["SPY"]
    return round((s.close.iloc[end]/s.open.iloc[start]-1)*100,4)

def run_window(start,end,label):
    base=simulate(start,end,0.0005); stress=simulate(start,end,0.0015)
    reasons=[]
    if base["trades"]<5: reasons.append("INSUFFICIENT EVIDENCE (<5 trades)")
    if base["max_drawdown_pct"]>10 or stress["max_drawdown_pct"]>10: reasons.append("max drawdown >10%")
    if base["net_profit"]<=0: reasons.append("nonpositive baseline profit")
    if base["profit_without_largest"]<=0: reasons.append("nonpositive without largest winner")
    if stress["net_profit"]<=0: reasons.append("nonpositive stressed profit")
    return {"label":label,"start_idx":start,"end_idx":end,"sessions":end-start+1,
            "start_date":str(pd.Timestamp(dates[start]).date()),
            "end_date":str(pd.Timestamp(dates[end]).date()),
            "spy_return_pct":spy_return(start,end),
            "baseline":{k:v for k,v in base.items() if k not in ("ledger","equity_curve")},
            "stress_net_profit":stress["net_profit"],
            "stress_return_pct":stress["return_pct"],
            "stress_max_drawdown_pct":stress["max_drawdown_pct"],
            "pass_all_gates":not reasons,"reasons":reasons,
            "_ledger":base["ledger"],"_equity":base["equity_curve"]}

# 1) Non-overlapping 300-session blocks from first tradable day, plus tail
blocks=[]; start=200; i=1
while start<N:
    end=min(start+299,N-1)
    blocks.append(run_window(start,end,f"W{i:02d}"))
    start=end+1; i+=1

# 2) Rolling 300-session windows, step 63
rolling=[]
s=200
while s+299<N:
    rolling.append(run_window(s,s+299,f"R{s}"))
    s+=63

# 3) One continuous account from first tradable day to the end
cont=simulate(200,N-1,0.0005); cont_stress=simulate(200,N-1,0.0015)
eq=pd.DataFrame(cont["equity_curve"]); eq["date"]=pd.to_datetime(eq.date)
yearly=[]
prev=100000.0
for year,g in eq.groupby(eq.date.dt.year):
    end_eq=float(g.equity.iloc[-1])
    yearly.append({"year":int(year),"equity_end":end_eq,
                   "return_pct":round((end_eq/prev-1)*100,4)})
    prev=end_eq
spy=px["SPY"]
continuous={"start_date":str(pd.Timestamp(dates[200]).date()),
            "end_date":str(pd.Timestamp(dates[-1]).date()),"sessions":N-200,
            "baseline":{k:v for k,v in cont.items() if k not in ("ledger","equity_curve")},
            "stress_net_profit":cont_stress["net_profit"],
            "stress_return_pct":cont_stress["return_pct"],
            "spy_return_pct":spy_return(200,N-1),"yearly":yearly}
pd.DataFrame(cont["ledger"]).to_csv(B/"results"/"continuous_ledger.csv",index=False)
eq.to_csv(B/"results"/"continuous_equity.csv",index=False)

def strip(windows):
    return [{k:v for k,v in w.items() if not k.startswith("_")} for w in windows]
out={"sessions_total":N,"first_date":str(pd.Timestamp(dates[0]).date()),
     "last_date":str(pd.Timestamp(dates[-1]).date()),
     "non_overlapping":strip(blocks),"rolling_step63":strip(rolling),
     "continuous":continuous}
(B/"results"/"walkforward.json").write_text(json.dumps(out,indent=2))

def flat(windows):
    rows=[]
    for w in windows:
        r={k:w[k] for k in ("label","start_date","end_date","sessions","spy_return_pct",
                            "stress_net_profit","pass_all_gates")}
        r.update({f"base_{k}":v for k,v in w["baseline"].items()})
        r["reasons"]="; ".join(w["reasons"]); rows.append(r)
    return pd.DataFrame(rows)
flat(blocks).to_csv(B/"results"/"non_overlapping.csv",index=False)
flat(rolling).to_csv(B/"results"/"rolling_step63.csv",index=False)

print(f"sessions {N} {out['first_date']}..{out['last_date']}")
print("\nNON-OVERLAPPING")
for w in blocks:
    b=w["baseline"]
    print(w["label"],w["start_date"],"..",w["end_date"],f"({w['sessions']})",
          "trades",b["trades"],"net",b["net_profit"],"wo",b["profit_without_largest"],
          "stress",w["stress_net_profit"],"dd",b["max_drawdown_pct"],
          "SPY%",w["spy_return_pct"],"PASS" if w["pass_all_gates"] else "FAIL:"+";".join(w["reasons"]))
print("\nROLLING step63 windows:",len(rolling))
rb=pd.DataFrame([w["baseline"] for w in rolling])
print("positive baseline:",int((rb.net_profit>0).sum()),"/",len(rolling))
print("pass all gates:",sum(w["pass_all_gates"] for w in rolling),"/",len(rolling))
print("median return%:",rb.return_pct.median(),"worst:",rb.return_pct.min(),"best:",rb.return_pct.max())
print("median trades:",rb.trades.median(),"median dd%:",rb.max_drawdown_pct.median(),"worst dd%:",rb.max_drawdown_pct.max())
print("\nCONTINUOUS",json.dumps(continuous,indent=2))
