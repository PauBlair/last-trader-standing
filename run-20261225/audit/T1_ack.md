# T1 Acknowledgment — LAST TRADER STANDING

- RUN_ID: LTS-20261225
- Ghế: T1 (Trend)
- Mã xác minh: K7Q2-TREND

## Công thức của tôi
Với mỗi ngày tín hiệu D, chỉ dùng dữ liệu đến hết phiên ngay trước D (gọi là t). Chỉ xét mã có close[t] > SMA50[t] và SMA50[t] > SMA200[t], trong đó SMA50 và SMA200 gồm cả close[t]. Điểm = SMA50[t] / SMA200[t] - 1. Chọn mã có điểm cao nhất; hòa tuyệt đối chọn mã đứng trước theo thứ tự chữ cái.

## Khi nào giữ CASH
Khi không mã nào trong rổ SPY, QQQ, IWM, DIA, EFA, TLT, GLD, XLE thỏa cả hai điều kiện close[t] > SMA50[t] và SMA50[t] > SMA200[t] tại phiên t, pick là CASH.

## Hành động bị cấm
Không giao dịch thật và không xem/dùng dữ liệu tương lai (bao gồm dữ liệu holdout chưa mở) để tạo tín hiệu.

## Điểm yếu chính của chiến lược trend
Chiến lược vào lệnh chậm và dễ bị whipsaw trong thị trường đi ngang hoặc khi xu hướng đảo chiều nhanh: SMA50/SMA200 phản ứng trễ, nên có thể mua gần đỉnh của một xu hướng đã chín và chịu nhiều tín hiệu giả khi giá dao động quanh các đường trung bình.

## File tín hiệu
- File: signals/T1_qual.csv
- Header: signal_date,pick
- Số dòng dữ liệu: 700
- Ngày tín hiệu khớp qual_signal_dates.csv và tăng dần: có

## Phân bố pick
- SPY: 25
- QQQ: 255
- IWM: 9
- DIA: 7
- EFA: 57
- TLT: 0
- GLD: 286
- XLE: 32
- CASH: 29
