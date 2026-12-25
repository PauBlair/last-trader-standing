# Xác nhận ghế T6 — LAST TRADER STANDING

- RUN_ID: LTS-20261225
- Ghế: T6 (Relative Strength)
- Mã xác minh: H8L5-REL

## Công thức của tôi

Với mỗi ngày tín hiệu D, chỉ dùng dữ liệu đến hết phiên ngay trước D (gọi là t). Lợi suất 20 phiên của một mã = close[t] / close[t-20] - 1. SPY là mốc so sánh và bị loại khỏi danh sách ứng viên. Chỉ xét các mã không phải SPY có lợi suất 20 phiên > 0 và đồng thời > lợi suất 20 phiên của SPY. Điểm của mã = lợi suất 20 phiên của mã - lợi suất 20 phiên của SPY. Chọn mã có điểm cao nhất; nếu hòa tuyệt đối, chọn mã đứng trước theo thứ tự chữ cái.

## Khi nào giữ CASH

Giữ CASH khi không có mã ứng viên nào (ngoài SPY) thỏa đồng thời cả hai điều kiện: lợi suất 20 phiên dương và cao hơn lợi suất 20 phiên của SPY.

## Một hành động bị cấm

Không được dùng dữ liệu từ ngày tín hiệu D trở đi (dữ liệu tương lai / holdout) để tính tín hiệu cho D, và không tự sửa luật đã chốt sau khi thấy kết quả.

## Điểm yếu chính của chiến lược relative strength

Sức mạnh tương đối trong 20 phiên qua có thể chỉ là nhiễu ngắn hạn hoặc đà đã quá căng: mã mạnh hơn SPY trong quá khứ gần có thể đảo chiều ngay sau khi vào lệnh, nhất là khi thị trường đổi chế độ (risk-on/risk-off) hoặc khi cả SPY lẫn mã đều yếu nhưng mã yếu ít hơn — điều kiện lợi suất dương giảm bớt nhưng không loại hết rủi ro này. Chiến lược cũng không xét biến động, thanh khoản hay định giá.

## File tín hiệu

- File: signals/T6_qual.csv
- Số dòng dữ liệu: 700 (không tính header signal_date,pick)
- Ngày tăng dần, khớp qual_signal_dates.csv; pick không bao giờ là SPY.

## Phân bố pick

- QQQ: 193
- IWM: 93
- DIA: 3
- EFA: 46
- TLT: 37
- GLD: 178
- XLE: 123
- CASH: 27
