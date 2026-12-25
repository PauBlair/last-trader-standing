# Kiểm toán độc lập — T3 (Reversal)

- RUN_ID: `LTS-20261225`
- Nguồn dữ liệu duy nhất: `data/qual_prices.csv` (7.192 dòng dữ liệu, 899 phiên, 2022-03-16 đến 2025-10-14, 8 mã DIA/EFA/GLD/IWM/QQQ/SPY/TLT/XLE). Không đọc dữ liệu holdout hay ghế khác.
- Luật T3 áp dụng: tín hiệu cho ngày D dùng dữ liệu đến hết phiên t ngay trước D; `đáy` = low thấp nhất của 10 phiên trước t; mã đạt điều kiện khi `low[t] < đáy < close[t]`; điểm `close[t]/đáy - 1`, chọn điểm cao nhất, hòa theo thứ tự chữ cái, không có mã đạt thì `CASH`.
- Phương pháp: tính lại bằng code (Python, đọc trực tiếp CSV; số học giao dịch bằng `Decimal`).

## 1. Tín hiệu ngày 2022-12-30

Phiên t ngay trước D=2022-12-30 là **2022-12-29**. Mười phiên trước t dùng để tính đáy: 2022-12-14 đến 2022-12-28.

| Mã | Đáy (10 phiên trước t) | Ngày đạt đáy | low[t] 2022-12-29 | close[t] 2022-12-29 | low[t] < đáy? | Đạt điều kiện? |
|---|---:|---|---:|---:|:---:|:---:|
| DIA | 325.6500 | 2022-12-22 | 330.1300 | 332.0600 | Không | Không |
| EFA | 65.0900 | 2022-12-19 | 66.0000 | 66.3200 | Không | Không |
| GLD | 165.1000 | 2022-12-15 | 168.5200 | 168.8500 | Không | Không |
| IWM | 170.3400 | 2022-12-28 | 171.4000 | 174.8500 | Không | Không |
| QQQ | 259.7300 | 2022-12-28 | 262.2500 | 266.4400 | Không | Không |
| SPY | 374.7700 | 2022-12-22 | 379.0800 | 383.4400 | Không | Không |
| TLT | 99.3500 | 2022-12-28 | 99.7900 | 100.6800 | Không | Không |
| XLE | 41.3400 | 2022-12-22 | 42.8100 | 43.4600 | Không | Không |

Cả 8 mã đều đóng cửa trên đáy (`đáy < close[t]`), nhưng **không mã nào có `low[t]` xuyên xuống dưới đáy** — điều kiện phá đáy thất bại không xảy ra ở bất kỳ mã nào. Do đó không có mã đạt điều kiện và tín hiệu đúng là **CASH**. Khẳng định "2022-12-30 = CASH" là đúng.

## 2. Giao dịch XLE

Đối chiếu giá với CSV: XLE mở cửa 2023-02-02 = 43.91 và mở cửa 2023-02-09 = 43.785, khớp giá mua/bán được nêu.

| Hạng mục | Phép tính | Kết quả | Giá trị được nêu | Khớp? |
|---|---|---:|---:|:---:|
| Giá trị mua | 455 × 43.91 | 19.979,05 | — | — |
| Phí vào (5 bp) | 19.979,05 × 0,0005 = 9,989525 | 9,99 | 9,99 | Có |
| Giá trị bán | 455 × 43.785 | 19.922,175 | — | — |
| Phí ra (5 bp) | 19.922,175 × 0,0005 = 9,9610875 | 9,96 | 9,96 | Có |
| Lãi/lỗ gộp | 19.922,175 − 19.979,05 = −56,875 | −56,88 | −56,88 | Có |
| Lãi/lỗ ròng | −56,875 − 9,989525 − 9,9610875 = −76,8256125 | −76,83 | −76,83 | Có |

Phí đúng 5 điểm cơ bản mỗi chiều trên giá trị giao dịch của chiều đó, làm tròn đến xu. Lãi/lỗ ròng −76,83 USD đúng cả khi tính từ phí chưa làm tròn lẫn khi trừ hai khoản phí đã làm tròn (−56,875 − 9,99 − 9,96 = −76,825 → −76,83).

## Kết luận

**AGREE** — Tín hiệu 2022-12-30 = CASH đúng theo luật T3 trên dữ liệu vòng loại, và toàn bộ số học của giao dịch XLE (phí vào 9,99; phí ra 9,96; gộp −56,88; ròng −76,83) đều chính xác.
