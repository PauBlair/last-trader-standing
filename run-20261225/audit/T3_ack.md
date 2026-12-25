# T3 Acknowledgment — LAST TRADER STANDING

- RUN_ID: LTS-20261225
- Ghế: T3 (Reversal)
- Mã xác minh: R9P3-REV

## Công thức của tôi

Với mỗi ngày tín hiệu D, chỉ dùng dữ liệu đến hết phiên ngay trước D (gọi là t). Với từng mã trong rổ SPY, QQQ, IWM, DIA, EFA, TLT, GLD, XLE, tìm đáy `low` thấp nhất của 10 phiên trước t (t-10..t-1), gọi là `floor10`. Chỉ xét mã có `low[t] < floor10` và `close[t] > floor10`. Điểm của mã đạt điều kiện là `close[t] / floor10 - 1`. Chọn mã có điểm cao nhất; hòa tuyệt đối chọn mã đứng trước theo thứ tự chữ cái.

## Khi nào giữ CASH

Giữ CASH khi không mã nào trong rổ thỏa đồng thời `low[t] < floor10` và `close[t] > floor10` tại phiên t ngay trước ngày tín hiệu.

## Một hành động bị cấm

Không đọc dữ liệu holdout, file tín hiệu hay kết quả của ghế khác, và không dùng dữ liệu từ ngày tín hiệu D trở đi để tính tín hiệu cho D.

## Điểm yếu chính của chiến lược reversal

Chiến lược dễ bắt dao rơi: một cú xuyên đáy rồi hồi lên trên đáy cũ có thể chỉ là nhịp hồi kỹ thuật ngắn trong một xu hướng giảm mạnh, sau đó giá tiếp tục phá đáy sâu hơn và gây lỗ; tín hiệu cũng nhạy với nhiễu một phiên và khoảng trống giá qua đêm.

## File tín hiệu

- File: `signals/T3_qual.csv`
- Header: `signal_date,pick`
- Số dòng dữ liệu: 700 (không tính header)
- Ngày tín hiệu tăng dần, khớp `data/qual_signal_dates.csv`.

## Phân bố pick

- SPY: 10
- QQQ: 20
- IWM: 36
- DIA: 26
- EFA: 13
- TLT: 49
- GLD: 22
- XLE: 38
- CASH: 486
