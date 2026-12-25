# T5 Acknowledgment — LAST TRADER STANDING

- RUN_ID: LTS-20261225
- Ghế: T5 (Mean Reversion)
- Mã xác minh: D2S7-MEAN

## Công thức của tôi

Với mỗi ngày tín hiệu D, tôi chỉ dùng dữ liệu đến hết phiên ngay trước D (gọi là t). SMA gồm cả close[t]. Chỉ xét mã có `close[t] < 0.97 * SMA20[t]` và `close[t] > SMA200[t]`. Điểm = `1 - close[t] / SMA20[t]`. Chọn mã có điểm cao nhất; hòa tuyệt đối chọn mã đứng trước theo thứ tự chữ cái.

## Khi nào giữ CASH

Khi không mã nào trong rổ thỏa đồng thời cả hai điều kiện trên tại phiên t, pick của ngày tín hiệu D là `CASH`.

## Một hành động bị cấm

Không dùng dữ liệu từ ngày tín hiệu D trở đi (dữ liệu tương lai/holdout) để tính tín hiệu, và không tự sửa luật/tham số sau khi đã chốt.

## Điểm yếu chính của mean reversion

Chiến lược dễ "bắt dao rơi": một nhịp giảm sâu dưới trung bình ngắn hạn có thể là khởi đầu của xu hướng giảm bền vững chứ không phải chiết khấu tạm thời, nên giá có thể tiếp tục giảm thay vì hồi về trung bình, đặc biệt khi điều kiện thị trường thay đổi cấu trúc.

## File tín hiệu

- File: `signals/T5_qual.csv`
- Header: `signal_date,pick`
- Số dòng dữ liệu: 700 (không tính header)
- Khoảng ngày tín hiệu: 2022-12-30 đến 2025-10-15

## Phân bố pick

- DIA: 1
- EFA: 5
- GLD: 11
- IWM: 31
- QQQ: 28
- SPY: 3
- TLT: 4
- XLE: 16
- CASH: 601
