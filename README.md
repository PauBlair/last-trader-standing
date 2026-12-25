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

Dữ liệu giá thô không nằm trong repo; chạy `fetch_data.py` /
`fetch_long.py` để lấy lại từ Yahoo Finance chart API. Giá là OHLC điều
chỉnh chia tách, không tái đầu tư cổ tức.

## Lưu ý

Nghiên cứu giả lập, không phải khuyến nghị đầu tư. Không có giao dịch thật,
không nối tài khoản môi giới, không cấp quyền dùng tiền thật cho ghế thắng.
