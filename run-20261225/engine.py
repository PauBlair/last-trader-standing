import json, math, sys
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
SYMBOLS = ["SPY","QQQ","IWM","DIA","EFA","TLT","GLD","XLE"]
SEATS = ["T1","T2","T3","T4","T5","T6"]
NAMES = {"T1":"Trend","T2":"Breakout","T3":"Reversal","T4":"Momentum",
         "T5":"Mean Reversion","T6":"Relative Strength"}

df = pd.read_csv(BASE/"data"/"prices.csv", parse_dates=["date"])
dates = sorted(df.date.unique())
assert len(dates) == 1200
px = {s: df[df.symbol==s].sort_values("date").reset_index(drop=True) for s in SYMBOLS}
for s in SYMBOLS:
    assert len(px[s]) == 1200
    assert (px[s].date.values == pd.DatetimeIndex(dates).values).all()

def sma(sym, n, t):
    return px[sym].close.iloc[t-n+1:t+1].mean()
def ret(sym, n, t):
    return px[sym].close.iloc[t]/px[sym].close.iloc[t-n]-1

def pick(seat, d):
    """Signal for entry day index d, using data through t=d-1."""
    t = d-1
    scores = {}
    for s in SYMBOLS:
        c = px[s].close.iloc[t]
        if seat == "T1":
            s50, s200 = sma(s,50,t), sma(s,200,t)
            if c > s50 > s200: scores[s] = s50/s200-1
        elif seat == "T2":
            hi = px[s].high.iloc[t-20:t].max()
            if c > hi: scores[s] = c/hi-1
        elif seat == "T3":
            lo = px[s].low.iloc[t-10:t].min()
            if px[s].low.iloc[t] < lo < c: scores[s] = c/lo-1
        elif seat == "T4":
            r10, r3 = ret(s,10,t), ret(s,3,t)
            if r10 > 0 and r3 > 0: scores[s] = r10
        elif seat == "T5":
            s20, s200 = sma(s,20,t), sma(s,200,t)
            if c < 0.97*s20 and c > s200: scores[s] = 1-c/s20
        elif seat == "T6":
            if s == "SPY": continue
            r, rsp = ret(s,20,t), ret("SPY",20,t)
            if r > 0 and r > rsp: scores[s] = r-rsp
    if not scores: return "CASH"
    best = max(scores.values())
    return sorted(s for s,v in scores.items() if v == best)[0]

def simulate(seat, start, end, cost_rate, picks):
    """Window = session indices start..end inclusive. picks: dict idx->symbol/CASH"""
    cash, pos, trades, equity = 100000.0, None, [], []
    for d in range(start, end+1):
        exited_today = False
        def do_exit(price, reason):
            nonlocal cash, pos, exited_today
            proceeds = pos["qty"]*price
            exit_cost = proceeds*cost_rate
            cash += proceeds - exit_cost
            net = (proceeds-exit_cost) - (pos["qty"]*pos["entry_price"]+pos["_entry_cost_raw"])
            public_pos = {k:v for k,v in pos.items() if not k.startswith("_")}
            trades.append({**public_pos, "exit_date": str(pd.Timestamp(dates[d]).date()),
                           "exit_price": round(price,6), "exit_cost": round(exit_cost,2),
                           "gross": round(pos["qty"]*(price-pos["entry_price"]),2),
                           "net": round(net,2), "reason": reason})
            pos, exited_today = None, True
        if pos is not None:
            bar = px[pos["symbol"]].iloc[d]
            if d >= pos["entry_idx"]+5:
                do_exit(bar.open, "time_exit_open" if bar.open > pos["stop"] else "gap_through_stop")
            elif bar.open <= pos["stop"]:
                do_exit(bar.open, "gap_through_stop")
            elif bar.low <= pos["stop"]:
                do_exit(pos["stop"], "stop")
        if pos is None and not exited_today:
            sym = picks[d]
            if sym != "CASH":
                bar = px[sym].iloc[d]
                qty = math.floor(0.20*cash/(bar.open*(1+cost_rate)))
                if qty > 0:
                    entry_cost = qty*bar.open*cost_rate
                    cash -= qty*bar.open + entry_cost
                    pos = {"seat":seat,"symbol":sym,"qty":qty,
                           "entry_date":str(pd.Timestamp(dates[d]).date()),
                           "entry_idx":d,"entry_price":round(bar.open,6),
                           "entry_cost":round(entry_cost,2),"_entry_cost_raw":entry_cost,
                           "stop":round(0.96*bar.open,6)}
                    if bar.low <= pos["stop"]:
                        do_exit(pos["stop"], "stop_entry_day")
        if pos is not None and d == end:
            do_exit(px[pos["symbol"]].iloc[d].close, "window_end_close")
        value = cash + (pos["qty"]*px[pos["symbol"]].iloc[d].close if pos else 0)
        equity.append({"date":str(pd.Timestamp(dates[d]).date()),"equity":round(value,2),"cash":round(cash,2)})
    eq = pd.DataFrame(equity)
    peak = eq.equity.cummax().clip(lower=100000)
    maxdd = float(((peak-eq.equity)/peak).max())
    net_profit = float(eq.equity.iloc[-1]-100000)
    closed_net = float(sum(t["net"] for t in trades))
    assert abs(net_profit-closed_net) < 1.0, (seat, net_profit, closed_net)
    winners = [t for t in trades if t["net"] > 0]
    largest = max(winners, key=lambda t: t["net"]) if winners else None
    return {"seat":seat,"name":NAMES[seat],"cost_bps":cost_rate*10000,
            "start_date":str(pd.Timestamp(dates[start]).date()),
            "end_date":str(pd.Timestamp(dates[end]).date()),
            "final_equity":round(float(eq.equity.iloc[-1]),2),
            "net_profit":round(net_profit,2),
            "return_pct":round(net_profit/1000,4),
            "trades":len(trades),
            "largest_winner_net": round(largest["net"],2) if largest else None,
            "largest_winner": largest,
            "profit_without_largest": round(net_profit-(largest["net"] if largest else 0),2),
            "max_drawdown_pct":round(maxdd*100,4),
            "total_costs":round(sum(t["entry_cost"]+t["exit_cost"] for t in trades),2),
            "ledger":trades,"equity_curve":equity}

def run_window(label, start, end, signal_suffix, seats):
    results = {}
    for seat in seats:
        # Independent recomputation vs trader-submitted file
        expected = {d: pick(seat,d) for d in range(start,end+1)}
        sub = pd.read_csv(BASE/"signals"/f"{seat}_{signal_suffix}.csv")
        assert list(sub.columns) == ["signal_date","pick"], seat
        assert len(sub) == end-start+1, (seat,len(sub))
        mismatches = []
        for i,d in enumerate(range(start,end+1)):
            exp_date = str(pd.Timestamp(dates[d]).date())
            if sub.signal_date.iloc[i] != exp_date or sub.pick.iloc[i] != expected[d]:
                mismatches.append({"date":exp_date,"submitted":sub.pick.iloc[i],"expected":expected[d]})
        assert not mismatches, (seat, mismatches[:5])
        base = simulate(seat,start,end,0.0005,expected)
        stress = simulate(seat,start,end,0.0015,expected)
        min_trades = 10 if label=="qualification" else 5
        reasons = []
        if base["trades"] < min_trades: reasons.append(f"INSUFFICIENT EVIDENCE: {base['trades']} trades < {min_trades}")
        if base["max_drawdown_pct"] > 10: reasons.append(f"baseline max drawdown {base['max_drawdown_pct']:.2f}% > 10%")
        if stress["max_drawdown_pct"] > 10: reasons.append(f"stressed max drawdown {stress['max_drawdown_pct']:.2f}% > 10%")
        if base["net_profit"] <= 0: reasons.append("nonpositive baseline profit")
        if base["profit_without_largest"] <= 0: reasons.append("nonpositive profit after removing largest winner")
        if stress["net_profit"] <= 0: reasons.append("nonpositive stressed profit")
        results[seat] = {"seat":seat,"name":NAMES[seat],"signal_rows_checked":len(sub),
                         "signal_mismatches":0,"baseline":base,"stress":stress,
                         "eliminated":bool(reasons),"reasons":reasons}
        # ledgers / equity as CSV evidence
        for tag,res in [("base",base),("stress",stress)]:
            pd.DataFrame(res["ledger"]).to_csv(BASE/"results"/f"{seat}_{label}_{tag}_ledger.csv",index=False)
            pd.DataFrame(res["equity_curve"]).to_csv(BASE/"results"/f"{seat}_{label}_{tag}_equity.csv",index=False)
        print(seat, NAMES[seat], "trades",base["trades"],
              "net",base["net_profit"],"wo_largest",base["profit_without_largest"],
              "stress_net",stress["net_profit"],"dd%",base["max_drawdown_pct"],
              "ELIMINATED" if reasons else "SURVIVES", "; ".join(reasons))
    (BASE/"results"/f"{label}.json").write_text(json.dumps(results,indent=2))
    return results

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "qual":
        run_window("qualification",200,899,"qual",SEATS)
    elif mode == "final":
        seats = sys.argv[2].split(",")
        run_window("holdout",900,1199,"final",seats)
