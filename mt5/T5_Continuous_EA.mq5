//+------------------------------------------------------------------+
//| T5_Continuous_EA.mq5                                             |
//| Last Trader Standing - T5 flavour, CONTINUOUS version for MT5    |
//|                                                                  |
//| Always-in-market variant: keeps InpMaxPositions positions open   |
//| at all times (default 4 x 20% of equity = ~80% invested).        |
//|  - Every symbol is ranked daily by dip score = 1 - close/SMA20   |
//|    on the last CLOSED D1 bar; symbols above SMA200 rank first,   |
//|    then deepest dip first. There is no entry threshold: empty    |
//|    slots are always refilled with the best-ranked symbols not    |
//|    already held.                                                 |
//|  - Refill happens on attach, on each new day, and within the     |
//|    hour after a stop-out frees a slot.                           |
//|  - Each position: fixed stop InpStopPercent below entry, time    |
//|    exit at the open of the 6th daily bar (hold max 5 bars),      |
//|    then the slot is immediately refilled.                        |
//|  - Long only, at most one position per symbol, no same-day       |
//|    re-entry into a symbol closed earlier that day.               |
//|                                                                  |
//| This is NOT the backtested T5 rule; it is an always-invested     |
//| demo experiment. Symbol names differ per broker: edit            |
//| InpSymbols to match Market Watch exactly. Demo only.             |
//+------------------------------------------------------------------+
#property copyright "Last Trader Standing research"
#property version   "1.00"
#property strict

#include <Trade/Trade.mqh>

input string InpSymbols           = "SPY,QQQ,IWM,DIA,EFA,TLT,GLD,XLE"; // Symbols (comma separated, exact broker names)
input double InpAllocationPercent = 20.0;   // Position notional, % of equity
input double InpStopPercent       = 4.0;    // Fixed stop loss, % below entry
input int    InpHoldBars          = 5;      // Max holding time in daily bars
input int    InpMaxPositions      = 4;      // Max concurrent positions
input long   InpMagic             = 20261226; // Magic number
input int    InpDeviationPoints   = 50;     // Max price deviation, points

CTrade   trade;
string   g_symbols[];
int      g_ma20[];
int      g_ma200[];
datetime g_lastDay = 0;
datetime g_lastFillAttempt = 0;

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

bool HasPosition(string symbol)
  {
   for(int i = PositionsTotal() - 1; i >= 0; i--)
      if(IsOurPosition(i) && PositionGetString(POSITION_SYMBOL) == symbol)
         return true;
   return false;
  }

// Did our position in this symbol close today (server time)?
// Prevents same-day re-entry into the same symbol.
bool ClosedToday(string symbol)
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
      if(HistoryDealGetString(ticket, DEAL_SYMBOL) != symbol)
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
      Print("T5C: InpSymbols is empty.");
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
         PrintFormat("T5C: symbol '%s' not found. Check the exact broker name in Market Watch.", g_symbols[i]);
         return INIT_FAILED;
        }
      g_ma20[i]  = iMA(g_symbols[i], PERIOD_D1, 20, 0, MODE_SMA, PRICE_CLOSE);
      g_ma200[i] = iMA(g_symbols[i], PERIOD_D1, 200, 0, MODE_SMA, PRICE_CLOSE);
      if(g_ma20[i] == INVALID_HANDLE || g_ma200[i] == INVALID_HANDLE)
        {
         PrintFormat("T5C: failed to create MA handles for %s", g_symbols[i]);
         return INIT_FAILED;
        }
     }
   PrintFormat("T5 EA ready. Symbols: %s | Allocation %.1f%%/position | Stop %.1f%% | Hold %d bars | Max %d positions",
               InpSymbols, InpAllocationPercent, InpStopPercent, InpHoldBars, InpMaxPositions);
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
            PrintFormat("T5C: time exit %s ticket %I64u after %d daily bars", symbol, ticket, barsAgo);
         else
            PrintFormat("T5C: time exit FAILED %s ticket %I64u retcode %u", symbol, ticket, trade.ResultRetcode());
        }
     }
  }

//+------------------------------------------------------------------+
//| Signal scan on a new daily bar                                   |
//+------------------------------------------------------------------+
void ScanAndEnter()
  {
   int slots = InpMaxPositions - CountOurPositions();
   if(slots <= 0)
     {
      PrintFormat("T5C: already at max %d positions, no new entries.", InpMaxPositions);
      return;
     }

   // Rank ALL symbols: above SMA200 first, then deepest dip.
   string candSymbols[];
   double candScores[];   // dip score plus 10 if above SMA200, for sorting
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
      bool above200 = close1 > sma200[0];
      double dip = 1.0 - close1 / sma20[0];
      PrintFormat("T5C scan %s close=%.5f SMA20=%.5f SMA200=%.5f dip=%.4f %s",
                  symbol, close1, sma20[0], sma200[0], dip, above200 ? "above200" : "below200");
      int k = ArraySize(candSymbols);
      ArrayResize(candSymbols, k + 1);
      ArrayResize(candScores, k + 1);
      candSymbols[k] = symbol;
      candScores[k]  = dip + (above200 ? 10.0 : 0.0);
     }

   if(ArraySize(candSymbols) == 0)
     {
      Print("T5C: no symbol data available yet, will retry.");
      return;
     }

   // Sort candidates by score, descending (simple selection sort, max 8 symbols).
   for(int a = 0; a < ArraySize(candSymbols); a++)
      for(int b = a + 1; b < ArraySize(candSymbols); b++)
         if(candScores[b] > candScores[a])
           {
            double ts = candScores[a];  candScores[a] = candScores[b];  candScores[b] = ts;
            string ty = candSymbols[a]; candSymbols[a] = candSymbols[b]; candSymbols[b] = ty;
           }

   int opened = 0;
   for(int i = 0; i < ArraySize(candSymbols) && opened < slots; i++)
     {
      string symbol = candSymbols[i];
      if(HasPosition(symbol))
        {
         PrintFormat("T5C: already holding %s, skipping.", symbol);
         continue;
        }
      if(ClosedToday(symbol))
        {
         PrintFormat("T5C: %s was closed today, no same-day re-entry.", symbol);
         continue;
        }
      double ask = SymbolInfoDouble(symbol, SYMBOL_ASK);
      double contractSize = SymbolInfoDouble(symbol, SYMBOL_TRADE_CONTRACT_SIZE);
      if(ask <= 0 || contractSize <= 0)
        {
         PrintFormat("T5C: no valid ask/contract size for %s", symbol);
         continue;
        }
      double equity   = AccountInfoDouble(ACCOUNT_EQUITY);
      double notional = equity * InpAllocationPercent / 100.0;
      double lots     = NormalizeVolume(symbol, notional / (ask * contractSize));
      if(lots <= 0)
        {
         PrintFormat("T5C: computed volume below broker minimum for %s (notional %.2f, ask %.5f). Skipping.",
                     symbol, notional, ask);
         continue;
        }
      double margin = 0.0;
      if(OrderCalcMargin(ORDER_TYPE_BUY, symbol, lots, ask, margin) &&
         margin > AccountInfoDouble(ACCOUNT_MARGIN_FREE))
        {
         PrintFormat("T5C: not enough free margin for %s (need %.2f). Skipping.", symbol, margin);
         continue;
        }
      int digits = (int)SymbolInfoInteger(symbol, SYMBOL_DIGITS);
      double sl = NormalizeDouble(ask * (1.0 - InpStopPercent / 100.0), digits);
      if(trade.Buy(lots, symbol, ask, sl, 0.0, "T5 Continuous"))
        {
         PrintFormat("T5C: BUY %s lots=%.4f ask=%.5f SL=%.5f score=%.4f", symbol, lots, ask, sl, candScores[i]);
         opened++;
        }
      else
         PrintFormat("T5C: BUY FAILED %s retcode %u (%s)", symbol, trade.ResultRetcode(), trade.ResultRetcodeDescription());
     }
   PrintFormat("T5C: opened %d new position(s), total now %d/%d.", opened, CountOurPositions(), InpMaxPositions);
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

   bool slotsOpen = CountOurPositions() < InpMaxPositions;
   bool throttleOk = (TimeCurrent() - g_lastFillAttempt >= 3600);
   if(newDay || (slotsOpen && throttleOk))
     {
      g_lastFillAttempt = TimeCurrent();
      ScanAndEnter();
     }
  }
//+------------------------------------------------------------------+
