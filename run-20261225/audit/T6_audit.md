# Kiểm toán độc lập T6 (Relative Strength) — RUN_ID=LTS-20261225

Phạm vi: chỉ dùng `data/qual_prices.csv` (899 phiên, 2022-03-16 đến 2025-10-14; 7.192 dòng = 899 × 8 mã). Không đọc holdout, không đọc dữ liệu ghế khác. Mọi số dưới đây tính lại bằng code từ file đó.

Luật T6 áp dụng: tín hiệu cho ngày D dùng dữ liệu đến hết phiên t ngay trước D; SPY là mốc và bị loại khỏi ứng viên; chỉ xét mã có lợi suất 20 phiên `close[t]/close[t-20] − 1 > 0` và lớn hơn lợi suất 20 phiên của SPY; điểm = hiệu hai lợi suất; chọn điểm cao nhất, hòa theo thứ tự chữ cái, không có mã đạt thì CASH.

## 1. Tín hiệu 2022-12-30 = GLD — ĐÚNG

Ngày tín hiệu D = 2022-12-30, nên t = 2022-12-29 và t−20 = 2022-11-30.

| Mã | close[t] 2022-12-29 | close[t−20] 2022-11-30 | Lợi suất 20 phiên | Hiệu so với SPY | Đạt điều kiện? |
|---|---:|---:|---:|---:|---|
| SPY (mốc) | 383.440002 | 407.679993 | −5.945838% | — | loại khỏi ứng viên |
| DIA | 332.059998 | 346.149994 | −4.070489% | +1.875349 pp | Không (lợi suất âm) |
| EFA | 66.320000 | 67.120003 | −1.191900% | +4.753938 pp | Không (lợi suất âm) |
| **GLD** | **168.850006** | **164.809998** | **+2.451313%** | **+8.397150 pp** | **Có** |
| IWM | 174.850006 | 187.369995 | −6.681960% | −0.736123 pp | Không |
| QQQ | 266.440002 | 293.359985 | −9.176433% | −3.230596 pp | Không |
| TLT | 100.680000 | 102.730003 | −1.995525% | +3.950312 pp | Không (lợi suất âm) |
| XLE | 43.459999 | 45.575001 | −4.640706% | +1.305132 pp | Không (lợi suất âm) |

Số quyết định: GLD là mã duy nhất có lợi suất 20 phiên dương (+2.451313%), đồng thời vượt SPY (−5.945838%) với hiệu +8.397150 điểm phần trăm. Không có hòa điểm cần xử lý. Do đó lựa chọn cho 2022-12-30 là **GLD**, khớp tín hiệu được giao kiểm tra.

## 2. Giao dịch GLD — số học và phí 5 bp/chiều ĐÚNG

Giá trong `qual_prices.csv`: GLD mở cửa 2022-12-30 = 169.259995 (169.25999450683594), mở cửa 2023-01-09 = 174.509995 (174.50999450683594). Ngày bán cách ngày mua đúng 5 phiên.

- Giá trị mua: 118 × 169.259995 = 19,972.67941 USD.
- Phí vào 5 bp: 19,972.67941 × 0.0005 = 9.986340 → **9.99 USD** (làm tròn cent). Khớp.
- Giá trị bán: 118 × 174.509995 = 20,592.17941 USD.
- Phí ra 5 bp: 20,592.17941 × 0.0005 = 10.296090 → **10.30 USD** (làm tròn cent). Khớp.
- Lãi gộp: 118 × (174.509995 − 169.259995) = 118 × 5.25 = **619.50 USD**. Khớp.
- Lãi ròng theo phí đã làm tròn cent: 619.50 − 9.99 − 10.30 = **599.21 USD**. Khớp số được giao.

Lưu ý làm tròn: nếu giữ phí chưa làm tròn đến cuối, lãi ròng = 619.50 − 9.986340 − 10.296090 = 599.217571 → 599.22 USD. Chênh lệch 0.01 USD thuần túy do quy ước làm tròn phí từng chiều về cent trước khi trừ; số 599.21 nhất quán với quy ước đó.

## Kết luận

**AGREE** — Tín hiệu 2022-12-30 = GLD đúng theo luật T6 (ứng viên duy nhất đạt điều kiện, hiệu lợi suất so với SPY +8.397150 pp), và giao dịch 118 GLD mua 169.259995 ngày 2022-12-30, bán 174.509995 ngày 2023-01-09 có phí 9.99/10.30 USD ở mức 5 bp/chiều, lãi gộp 619.50 USD, lãi ròng 599.21 USD theo quy ước làm tròn phí về cent.
