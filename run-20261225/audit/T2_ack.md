# Xác nhận ghế T2 — LAST TRADER STANDING

- RUN_ID: LTS-20261225
- Ghế: T2 (Breakout Trader)
- Mã xác minh: M4X8-BREAK

## Công thức của tôi

Với mỗi ngày tín hiệu D, tôi chỉ dùng dữ liệu đến hết phiên t ngay trước D. Một mã chỉ đạt điều kiện khi `close[t]` cao hơn hẳn đỉnh `high` cao nhất của 20 phiên trước t (t-20 đến t-1, không gồm t). Điểm của mã đạt điều kiện là `close[t] / đỉnh_20_phiên_trước - 1`. Tôi chọn mã có điểm cao nhất; nếu hòa tuyệt đối, chọn mã đứng trước theo thứ tự chữ cái.

## Khi nào giữ CASH

Tôi giữ CASH khi không mã nào trong rổ SPY, QQQ, IWM, DIA, EFA, TLT, GLD, XLE đóng cửa trên đỉnh 20 phiên trước của chính nó tại phiên t.

## Một hành động bị cấm

Không được dùng dữ liệu của ngày tín hiệu D hoặc dữ liệu tương lai/holdout để chọn mã, và không được tự sửa luật hay tham số sau khi đã chốt.

## Điểm yếu chính của chiến lược breakout

Breakout dễ mua phải cú phá vỡ giả ở cuối một nhịp tăng đã mệt: giá vừa vượt đỉnh cũ nhưng không có lực mua tiếp diễn, nên vị thế vào đúng vùng dễ bị đảo chiều và quét dừng lỗ, đặc biệt trong thị trường đi ngang nhiều nhiễu.

## File tín hiệu

- File: `signals/T2_qual.csv`
- Số dòng dữ liệu: 700 (không tính header `signal_date,pick`)
- Ngày tín hiệu: 2022-12-30 đến 2025-10-15, tăng dần, khớp `qual_signal_dates.csv`

## Phân bố pick

- DIA: 32
- EFA: 42
- GLD: 76
- IWM: 28
- QQQ: 62
- SPY: 18
- TLT: 29
- XLE: 31
- CASH: 382
