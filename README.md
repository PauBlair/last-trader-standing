# Last Trader Standing

Cuộc thi tuyển trader giả lập với sáu chiến lược (Trend, Breakout, Reversal,
Momentum, Mean Reversion, Relative Strength) trên rổ 8 ETF: SPY, QQQ, IWM,
DIA, EFA, TLT, GLD, XLE. Mỗi ghế có vốn giả lập riêng, cùng dữ liệu, cùng
chi phí; ghế thắng vẫn bị loại nếu bỏ lệnh thắng lớn nhất mà thành lỗ, nếu
lỗ khi chi phí tăng gấp ba, hoặc nếu gãy ở giai đoạn holdout chưa từng thấy.

## Kết quả chính

- Run `LTS-20261225` (1.200 phiên, vòng loại 700 + holdout 300): ghế được
  tuyển là **T5 Mean Reversion** — vòng loại +6.342 USD, holdout +2.450 USD
  trên vốn giả lập 100.000 USD mỗi vòng, max drawdown khoảng 2,2–2,5%.
- Walk-forward 2005–2026 (5.530 phiên): T5 đạt mọi cổng ở 10/18 cửa sổ
  300 phiên không chồng lấp và 40/80 cửa sổ trượt; chạy liên tục khoảng
  21 năm lãi +19,69% (khoảng 0,85%/năm) với tỷ trọng lệnh tối đa 20%.
  Phòng thủ tốt, sinh lời yếu — không đủ bằng chứng để dùng tiền thật.

## Cấu trúc

- `prompt/` — bản prompt tương đương, dán vào trợ lý AI để chạy lại cuộc thi.
- `reports/` — báo cáo tuyển dụng và báo cáo walk-forward của T5.
- `run-20261225/` — code lấy dữ liệu, engine backtest, tín hiệu của sáu ghế,
  biên bản kiểm toán, sổ giao dịch và đường vốn.
- `walkforward-t5/` — code walk-forward và kết quả từng cửa sổ.
- `mt5/` — Expert Advisor MQL5 của ghế T5 để chạy demo trên MetaTrader 5.

Dữ liệu giá thô không nằm trong repo; chạy `fetch_data.py` /
`fetch_long.py` để lấy lại từ Yahoo Finance chart API. Giá là OHLC điều
chỉnh chia tách, không tái đầu tư cổ tức.

## Cách chạy

Cần Python 3.10+ và pandas:

```bash
git clone https://github.com/PauBlair/last-trader-standing.git
cd last-trader-standing
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Chạy lại cuộc thi sáu ghế (lấy 1.200 phiên gần nhất, vòng loại rồi holdout
cho hai ghế sống sót của run gốc; kết quả ghi vào `run-20261225/results/`,
báo cáo ở `run-20261225/REPORT.md`):

```bash
cd run-20261225
python3 fetch_data.py
python3 engine.py qual
python3 engine.py final T2,T5
python3 make_report.py
cd ..
```

Chạy walk-forward của T5 từ 2005 đến nay (kết quả ở
`walkforward-t5/results/`, báo cáo ở `walkforward-t5/REPORT.md`):

```bash
cd walkforward-t5
python3 fetch_long.py
python3 walkforward.py
python3 make_report.py
```

Lưu ý: `fetch_data.py` lấy 1.200 phiên gần nhất tại thời điểm chạy, nên
chạy ở ngày khác sẽ cho cửa sổ khác run gốc và tín hiệu có sẵn trong
`signals/` có thể không còn khớp; engine sẽ báo lỗi lệch tín hiệu thay vì
âm thầm cho kết quả sai. Muốn chạy một cuộc thi mới hoàn toàn, dùng bản
prompt trong `prompt/` với trợ lý AI của bạn.

## Chạy demo trên MT5

`mt5/T5_MeanReversion_EA.mq5` là EA của ghế T5: mỗi ngày mới, nó quét
8 mã trên khung D1 theo đúng luật đã khóa và mua các mã đạt điều kiện theo
thứ tự giảm sâu nhất, tối đa 4 lệnh cùng lúc (`InpMaxPositions`, đặt 1 nếu
muốn đúng bản gốc một lệnh), mỗi lệnh giá trị 20% equity, dừng lỗ cố định
−4%, đóng lệnh ở mở cửa phiên thứ sáu, không vào lại mã vừa đóng trong
ngày. Trên dữ liệu 2005–2026, bản 4 lệnh đánh 443 lệnh so với 267 lệnh
của bản gốc, lãi +40,88% so với +19,69%, drawdown 9,22% so với 6,49%.

Ngoài ra có `mt5/T5_Continuous_EA.mq5`: bản luôn có lệnh, giữ 4 vị thế
mỗi lúc (khoảng 80% equity), xếp hạng 8 mã mỗi ngày theo độ giảm so với
SMA20 (mã trên SMA200 xếp trước) và lấp ngay chỗ trống khi lệnh đóng hoặc
chạm dừng lỗ. Đây là bản thử nghiệm demo, không phải luật T5 đã kiểm chứng.

1. Trong MT5, mở **File → Open Data Folder**, chép file `.mq5` vào
   `MQL5/Experts/`.
2. Mở file bằng MetaEditor và bấm **Compile** (F7).
3. Kéo EA lên một biểu đồ bất kỳ, bật **Algo Trading**, và trong tab
   Inputs sửa `InpSymbols` cho khớp tên mã của broker (ví dụ `SPY.US`
   nếu broker dùng hậu tố). EA cần đủ 200 nến D1 cho mỗi mã.
4. Chỉ chạy tài khoản demo. Tên mã, múi giờ nến D1 của server, spread và
   phí của broker đều khác dữ liệu backtest, nên kết quả demo sẽ lệch.

## Lưu ý

Nghiên cứu giả lập, không phải khuyến nghị đầu tư. Không có giao dịch thật,
không nối tài khoản môi giới, không cấp quyền dùng tiền thật cho ghế thắng.
