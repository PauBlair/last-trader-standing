# Xác nhận ghế T4 — LAST TRADER STANDING

- RUN_ID: LTS-20261225
- Ghế: T4 (Momentum)
- Mã xác minh: V6N1-MOM
- File tín hiệu: `signals/T4_qual.csv`
- Số dòng dữ liệu tín hiệu: 700 (không tính header)

## Công thức của tôi

Với mỗi ngày tín hiệu D, tôi chỉ dùng dữ liệu đến hết phiên ngay trước D, gọi phiên đó là t. Với mỗi mã trong rổ SPY, QQQ, IWM, DIA, EFA, TLT, GLD, XLE, tôi tính lợi suất N phiên bằng `close[t] / close[t-N] - 1`. Tôi chỉ xét các mã có lợi suất 10 phiên > 0 và lợi suất 3 phiên > 0. Điểm của mã là lợi suất 10 phiên. Tôi chọn mã có điểm cao nhất; nếu hòa tuyệt đối, tôi chọn mã đứng trước theo thứ tự chữ cái. Tôi không thêm bộ lọc nào khác.

## Khi nào giữ CASH

Tôi chọn `CASH` khi không có mã nào trong rổ đồng thời có lợi suất 10 phiên > 0 và lợi suất 3 phiên > 0 tại phiên t.

## Một hành động bị cấm

Không dùng dữ liệu từ ngày tín hiệu D trở đi (kể cả dữ liệu holdout chưa mở) để quyết định lựa chọn cho ngày D; cũng không đặt lệnh thật.

## Điểm yếu chính của chiến lược momentum

Momentum dễ mua đúng lúc xu hướng ngắn hạn đã quá nóng hoặc đông người cùng theo đuổi, nên khi thị trường đảo chiều đột ngột chiến lược có thể vào lệnh ngay trước một cú giảm mạnh và chịu lỗ nhanh trước khi tín hiệu kịp yếu đi.

## Phân bố lựa chọn trong file tín hiệu

- DIA: 25
- EFA: 43
- GLD: 134
- IWM: 78
- QQQ: 146
- SPY: 9
- TLT: 72
- XLE: 114
- CASH: 79

Tổng số ngày: 700
