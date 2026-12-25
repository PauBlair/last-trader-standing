# LAST TRADER STANDING — Báo cáo tuyển dụng

- RUN_ID: `LTS-20261225`
- Chế độ: sáu agent trader riêng cho vòng loại; hai ghế sống sót chạy holdout; kiểm toán độc lập từng ghế
- Dữ liệu: Yahoo Finance chart API, lấy lúc 2026-12-25T04:56:35.187105+00:00; 1.200 phiên 2022-03-16 → 2026-12-24; rổ SPY, QQQ, IWM, DIA, EFA, TLT, GLD, XLE; OHLC điều chỉnh chia tách, không tái đầu tư cổ tức
- Làm nóng: 2022-03-16 → 2022-12-29
- Vòng loại: 2022-12-30 → 2025-10-15 (700 phiên)
- Holdout: 2025-10-16 → 2026-12-24 (300 phiên)
- Giả định: vốn giả lập 100.000 USD/ghế/vòng, mỗi lệnh tối đa 20% tiền mặt, long only, giữ tối đa 5 phiên, dừng lỗ cố định -4%, phí gốc 5bp/chiều, kịch bản căng thẳng 15bp/chiều
- Trạng thái: `READY` — đã chạy xong, không giao dịch thật

## 01. Bảng xếp hạng gốc — vòng loại

| Ghế | Chiến lược | Lệnh | Lãi gốc (USD) | Lệnh thắng lớn nhất | Lãi bỏ lệnh đó | Lãi phí 15bp | Max DD gốc | Kết quả |
|---|---|---:|---:|---:|---:|---:|---:|---|
| T5 | Mean Reversion | 29 | +6,342.19 | +1,267.10 | +5,075.09 | +5,106.01 | 2.22% | SỐNG SÓT |
| T2 | Breakout | 86 | +4,357.83 | +1,139.24 | +3,218.59 | +846.05 | 2.86% | SỐNG SÓT |
| T1 | Trend | 118 | +3,634.27 | +1,122.49 | +2,511.78 | -1,145.77 | 5.94% | BỊ LOẠI |
| T6 | Relative Strength | 118 | +2,066.70 | +1,147.50 | +919.20 | -2,608.14 | 7.26% | BỊ LOẠI |
| T3 | Reversal | 75 | +1,294.18 | +1,189.18 | +105.00 | -1,743.67 | 7.89% | BỊ LOẠI |
| T4 | Momentum | 115 | -646.59 | +1,169.77 | -1,816.36 | -5,091.18 | 6.16% | BỊ LOẠI |

Tham chiếu: SPY mua tại mở cửa đầu vòng loại, bán tại đóng cửa cuối vòng loại: +74.75% (không trừ phí, không cùng mức phơi nhiễm vốn).

## 02. Ai bị loại

- **T1 Trend**: nonpositive stressed profit
- **T2 Breakout**: qua mọi cổng vòng loại
- **T3 Reversal**: nonpositive stressed profit
- **T4 Momentum**: nonpositive baseline profit; nonpositive profit after removing largest winner; nonpositive stressed profit
- **T5 Mean Reversion**: qua mọi cổng vòng loại
- **T6 Relative Strength**: nonpositive stressed profit

Người dẫn đầu vòng loại là T5 Mean Reversion và T5 sống sót. Bốn ghế có lãi gốc vẫn bị loại, chủ yếu vì lỗ khi chi phí tăng gấp ba.

## 03. Vòng chung kết — holdout

| Ghế | Chiến lược | Lệnh | Lãi gốc (USD) | Lệnh thắng lớn nhất | Lãi bỏ lệnh đó | Lãi phí 15bp | Max DD gốc | Kết quả |
|---|---|---:|---:|---:|---:|---:|---:|---|
| T5 | Mean Reversion | 29 | +2,450.09 | +1,151.00 | +1,299.09 | +1,247.99 | 2.52% | SỐNG SÓT |
| T2 | Breakout | 36 | -1,290.01 | +984.90 | -2,274.91 | -2,681.15 | 3.14% | BỊ LOẠI |
| T1 | Trend | — | — | — | — | — | — | NOT TESTED |
| T3 | Reversal | — | — | — | — | — | — | NOT TESTED |
| T4 | Momentum | — | — | — | — | — | — | NOT TESTED |
| T6 | Relative Strength | — | — | — | — | — | — | NOT TESTED |

Tham chiếu: SPY mua tại mở cửa đầu holdout, bán tại đóng cửa cuối holdout: +11.01% (không trừ phí, phơi nhiễm vốn cao hơn nhiều so với các ghế).

T2 Breakout bị loại ở holdout: lỗ gốc, lỗ sau khi bỏ lệnh thắng lớn nhất và lỗ ở kịch bản phí cao.

## 04. Quyết định tuyển

**Tuyển T5 — Mean Reversion làm ghế thắng nghiên cứu.**

- Vòng loại: +6,342.19 USD (+6.34% trên vốn), 29 lệnh, max drawdown 2.22%.
- Holdout: +2,450.09 USD (+2.45% trên vốn), 29 lệnh, max drawdown 2.52%.
- Bỏ lệnh thắng lớn nhất vẫn dương ở cả hai vòng: vòng loại +5,075.09 USD, holdout +1,299.09 USD.
- Phí gấp ba vẫn dương ở cả hai vòng: vòng loại +5,106.01 USD, holdout +1,247.99 USD.

### Vì sao chưa nên tin quá mức

- Lệnh thắng lớn nhất ở holdout chiếm 47.0% tổng lãi holdout của T5; qua cổng loại nhưng mức phụ thuộc vẫn cao.
- Mỗi vòng T5 chỉ có 29 lệnh và phần lớn thời gian giữ tiền mặt; mẫu nhỏ, một chế độ thị trường khác có thể đảo kết quả.
- Mỗi lệnh chỉ dùng tối đa 20% tiền mặt nên cả lãi và drawdown đều bị nén; không so trực tiếp với mua-giữ 100% vốn.
- Giá không gồm cổ tức tái đầu tư, rổ ETF cố định ở hiện tại có thiên lệch sống sót, và khớp dừng lỗ là mô hình chứ không bảo đảm giá khớp thật.
- Sáu agent là các subagent riêng nhưng dùng chung hệ thống file/ngữ cảnh điều phối; tính độc lập là thủ tục, được bù bằng việc giám khảo tính lại 100% tín hiệu và khớp từng dòng.
- Đây là nghiên cứu giả lập, không phải khuyến nghị đầu tư; ghế thắng không được cấp quyền dùng tiền thật.

## 05. Hồ sơ kiểm toán

- Tín hiệu vòng loại: 6 file × 700 dòng, giám khảo tính lại độc lập, khớp 700/700 mỗi ghế, 0 dòng lệch.
- Tín hiệu holdout: T2 và T5, mỗi file 300 dòng, khớp 300/300 mỗi ghế, 0 dòng lệch.
- Kiểm toán từng ghế vòng loại: tín hiệu đầu tiên và giao dịch đầu tiên đều AGREE (chênh tối đa 1 cent do làm tròn phí).
- Kiểm toán holdout T2/T5: tín hiệu và giao dịch đầu tiên đều đúng; kiểm toán bắt được lệch làm tròn 1 cent trong sổ T2, engine đã sửa để tính lãi ròng từ phí chưa làm tròn và chạy lại toàn bộ, kết quả chính không đổi.
- Dữ liệu: 9.600 dòng giá, đủ 8 mã × 1.200 phiên, không trùng/thiếu, OHLC hợp lệ.
- Sổ giao dịch, đường vốn, file tín hiệu, xác nhận ghế và biên bản kiểm toán nằm trong thư mục chạy `run-20261225`.
