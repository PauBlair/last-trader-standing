//+------------------------------------------------------------------+
//| T5_MeanReversion_EA.mq5                                          |
//| Last Trader Standing - seat T5 (Mean Reversion) for MT5 demo     |
//|                                                                  |
//| Rule (locked, same as the Python backtest):                      |
//|  - On each new D1 bar, look at the last CLOSED daily bar.        |
//|  - Candidate: close < 0.97 * SMA20 and close > SMA200.           |
//|  - Score = 1 - close / SMA20. Buy the highest score only.        |
//|  - One position at a time, long only, no leverage setting here.  |
//|  - Position notional = InpAllocationPercent of account equity.   |
//|  - Fixed stop loss InpStopPercent below entry. Never moved.      |
//|  - Time exit at the open of the 6th daily bar counting the       |
//|    entry bar as bar 1 (hold at most 5 daily bars).               |
//|  - No re-entry on the same day a position was closed.            |
//|                                                                  |
//| IMPORTANT: symbol names differ per broker. If your broker uses   |
//| suffixes (e.g. SPY.US, SPY.cash), edit InpSymbols to match the   |
//| exact names in Market Watch. Daily bars follow the broker       |
//| server timezone, which may differ from the US session used in    |
//| the backtest. Demo-test first. This is research code, not        |
//| investment advice.                                               |
//+------------------------------------------------------------------+
#property copyright "Last Trader Standing research"
#property version   "1.00"
#property strict

#include <Trade/Trade.mqh>

input string InpSymbols           = "SPY,QQQ,IWM,DIA,EFA,TLT,GLD,XLE"; // Symbols (comma separated, exact broker names)
input double InpAllocationPercent = 20.0;   // Position notional, % of equity
input double InpStopPercent       = 4.0;    // Fixed stop loss, % below entry
input int    InpHoldBars          = 5;      // Max holding time in daily bars
input long   InpMagic             = 20261225; // Magic number
input int    InpDeviationPoints   = 50;     // Max price deviation, points

CTrade   trade;
string   g_symbols[];
int      g_ma20[];
int      g_ma200[];
datetime g_lastDay = 0;

//+------------------------------------------------------------------+
//| Helpers                                                          |
//+------------------------------------------------------------------+
datetime DayStart(datetime t)
  {
   MqlDateTime dt;
   TimeToStruct(t, dt);
   dt.hour = 0; dt.min = 0; dt.sec = 0;
   return StructToTime(dt);
  }

bool IsOurPosition(int index)
  {
   if(!PositionSelectByTicket(PositionGetTicket(index)))
      return false;
   return PositionGetInteger(POSITION_MAGIC) == InpMagic;
  }

int CountOurPositions()
  {
   int count = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
      if(IsOurPosition(i))
         count++;
   return count;
  }

// Did one of our positions close today (server time)? Prevents same-day re-entry.
bool ClosedToday()
  {
   datetime from = DayStart(TimeCurrent());
   if(!HistorySelect(from, TimeCurrent()))
      return false;
   for(int i = HistoryDealsTotal() - 1; i >= 0; i--)
     {
      ulong ticket = HistoryDealGetTicket(i);
      if(ticket == 0)
         continue;
      if(HistoryDealGetInteger(ticket, DEAL_MAGIC) != InpMagic)
         continue;
      long entry = HistoryDealGetInteger(ticket, DEAL_ENTRY);
      if(entry == DEAL_ENTRY_OUT || entry == DEAL_ENTRY_OUT_BY)
         return true;
     }
   return false;
  }

double NormalizeVolume(string symbol, double lots)
  {
   double step = SymbolInfoDouble(symbol, SYMBOL_VOLUME_STEP);
   double vmin = SymbolInfoDouble(symbol, SYMBOL_VOLUME_MIN);
   double vmax = SymbolInfoDouble(symbol, SYMBOL_VOLUME_MAX);
   if(step > 0)
      lots = MathFloor(lots / step) * step;
   if(lots < vmin)
      return 0.0;
   if(lots > vmax)
      lots = vmax;
   return NormalizeDouble(lots, 8);
  }

//+------------------------------------------------------------------+
//| Expert initialization                                            |
//+------------------------------------------------------------------+
int OnInit()
  {
   trade.SetExpertMagicNumber(InpMagic);
   trade.SetDeviationInPoints(InpDeviationPoints);

   string parts[];
   int n = StringSplit(InpSymbols, ',', parts);
   if(n <= 0)
     {
      Print("T5 EA: InpSymbols is empty.");
      return INIT_PARAMETERS_INCORRECT;
     }
   ArrayResize(g_symbols, n);
   ArrayResize(g_ma20, n);
   ArrayResize(g_ma200, n);

   for(int i = 0; i < n; i++)
     {
      StringTrimLeft(parts[i]);
      StringTrimRight(parts[i]);
      g_symbols[i] = parts[i];
      if(!SymbolSelect(g_symbols[i], true))
        {
         PrintFormat("T5 EA: symbol '%s' not found. Check the exact broker name in Market Watch.", g_symbols[i]);
         return INIT_FAILED;
        }
      g_ma20[i]  = iMA(g_symbols[i], PERIOD_D1, 20, 0, MODE_SMA, PRICE_CLOSE);
      g_ma200[i] = iMA(g_symbols[i], PERIOD_D1, 200, 0, MODE_SMA, PRICE_CLOSE);
      if(g_ma20[i] == INVALID_HANDLE || g_ma200[i] == INVALID_HANDLE)
        {
         PrintFormat("T5 EA: failed to create MA handles for %s", g_symbols[i]);
         return INIT_FAILED;
        }
     }
   PrintFormat("T5 EA ready. Symbols: %s | Allocation %.1f%% | Stop %.1f%% | Hold %d bars",
               InpSymbols, InpAllocationPercent, InpStopPercent, InpHoldBars);
   return INIT_SUCCEEDED;
  }

void OnDeinit(const int reason)
  {
   for(int i = 0; i < ArraySize(g_ma20); i++)
     {
      if(g_ma20[i] != INVALID_HANDLE)  IndicatorRelease(g_ma20[i]);
      if(g_ma200[i] != INVALID_HANDLE) IndicatorRelease(g_ma200[i]);
     }
  }

//+------------------------------------------------------------------+
//| Close positions that reached the time exit                       |
//+------------------------------------------------------------------+
void ManagePositions()
  {
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      if(!IsOurPosition(i))
         continue;
      string   symbol   = PositionGetString(POSITION_SYMBOL);
      datetime openTime = (datetime)PositionGetInteger(POSITION_TIME);
      int barsAgo = iBarShift(symbol, PERIOD_D1, openTime, false);
      // barsAgo >= InpHoldBars means we are at the open of bar
      // InpHoldBars+1 counting the entry bar as bar 1.
      if(barsAgo >= InpHoldBars)
        {
         ulong ticket = PositionGetTicket(i);
         if(trade.PositionClose(ticket))
            PrintFormat("T5 EA: time exit %s ticket %I64u after %d daily bars", symbol, ticket, barsAgo);
         else
            PrintFormat("T5 EA: time exit FAILED %s ticket %I64u retcode %u", symbol, ticket, trade.ResultRetcode());
        }
     }
  }

//+------------------------------------------------------------------+
//| Signal scan on a new daily bar                                   |
//+------------------------------------------------------------------+
void ScanAndEnter()
  {
   if(CountOurPositions() > 0)
      return;
   if(ClosedToday())
     {
      Print("T5 EA: position already closed today, no re-entry.");
      return;
     }

   string bestSymbol = "";
   double bestScore  = -1.0;

   for(int i = 0; i < ArraySize(g_symbols); i++)
     {
      string symbol = g_symbols[i];
      double close1 = iClose(symbol, PERIOD_D1, 1);
      double sma20[], sma200[];
      if(close1 <= 0)
         continue;
      if(CopyBuffer(g_ma20[i], 0, 1, 1, sma20) != 1)
         continue;
      if(CopyBuffer(g_ma200[i], 0, 1, 1, sma200) != 1)
         continue;
      if(sma20[0] <= 0 || sma200[0] <= 0)
         continue;
      bool candidate = (close1 < 0.97 * sma20[0]) && (close1 > sma200[0]);
      PrintFormat("T5 EA scan %s close=%.5f SMA20=%.5f SMA200=%.5f %s",
                  symbol, close1, sma20[0], sma200[0], candidate ? "CANDIDATE" : "-");
      if(!candidate)
         continue;
      double score = 1.0 - close1 / sma20[0];
      // Highest score wins; exact tie keeps the alphabetically earlier symbol
      // because we only replace on a strictly greater score and symbols are
      // expected to be listed in alphabetical order.
      if(score > bestScore)
        {
         bestScore  = score;
         bestSymbol = symbol;
        }
     }

   if(bestSymbol == "")
     {
      Print("T5 EA: no candidate today, staying in cash.");
      return;
     }

   double ask = SymbolInfoDouble(bestSymbol, SYMBOL_ASK);
   double contractSize = SymbolInfoDouble(bestSymbol, SYMBOL_TRADE_CONTRACT_SIZE);
   if(ask <= 0 || contractSize <= 0)
     {
      PrintFormat("T5 EA: no valid ask/contract size for %s", bestSymbol);
      return;
     }
   double equity   = AccountInfoDouble(ACCOUNT_EQUITY);
   double notional = equity * InpAllocationPercent / 100.0;
   double lots     = NormalizeVolume(bestSymbol, notional / (ask * contractSize));
   if(lots <= 0)
     {
      PrintFormat("T5 EA: computed volume below broker minimum for %s (notional %.2f, ask %.5f). Skipping.",
                  bestSymbol, notional, ask);
      return;
     }
   int digits = (int)SymbolInfoInteger(bestSymbol, SYMBOL_DIGITS);
   double sl = NormalizeDouble(ask * (1.0 - InpStopPercent / 100.0), digits);

   if(trade.Buy(lots, bestSymbol, ask, sl, 0.0, "T5 MeanReversion"))
      PrintFormat("T5 EA: BUY %s lots=%.4f ask=%.5f SL=%.5f score=%.4f", bestSymbol, lots, ask, sl, bestScore);
   else
      PrintFormat("T5 EA: BUY FAILED %s retcode %u (%s)", bestSymbol, trade.ResultRetcode(), trade.ResultRetcodeDescription());
  }

//+------------------------------------------------------------------+
//| Tick                                                             |
//+------------------------------------------------------------------+
void OnTick()
  {
   datetime today = DayStart(TimeCurrent());
   bool newDay = (today != g_lastDay);
   if(newDay)
      g_lastDay = today;

   ManagePositions();

   if(newDay)
      ScanAndEnter();
  }
//+------------------------------------------------------------------+
