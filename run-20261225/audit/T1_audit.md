# Kiểm toán độc lập T1 (Trend) — RUN_ID=LTS-20261225

- Nguồn duy nhất: `data/qual_prices.csv` (7.192 dòng, 899 phiên, 2022-03-16 đến 2025-10-14). Không đọc dữ liệu holdout hay ghế khác.
- Phương pháp: tính lại bằng code (Python, thư viện chuẩn) từ giá đóng cửa; số học giao dịch kiểm bằng `Decimal`.

## 1. Tín hiệu ngày 2022-12-30

Tín hiệu ngày D dùng dữ liệu đến hết phiên trước, tức 2022-12-29. Tại phiên đó mỗi mã có đúng 200 quan sát đóng cửa, đủ cho SMA200. SMA50/SMA200 gồm giá đóng cửa của phiên xét (2022-12-29). Điều kiện: `close > SMA50` và `SMA50 > SMA200`; điểm `= SMA50/SMA200 − 1`.

| Mã | Close 2022-12-29 | SMA50 | SMA200 | Đạt điều kiện | Điểm |
|---|---:|---:|---:|:---:|---:|
| DIA | 332.059998 | 331.444399 | 324.673699 | Có | 0.0208538583 (2.085386%) |
| EFA | 66.320000 | 63.898600 | 64.869100 | Không | −0.0149608952 |
| GLD | 168.850006 | 162.001799 | 166.321650 | Không | −0.0259728684 |
| IWM | 174.850006 | 179.611800 | 183.030800 | Không | −0.0186799183 |
| QQQ | 266.440002 | 278.115201 | 299.949000 | Không | −0.0727917060 |
| SPY | 383.440002 | 388.763400 | 400.184901 | Không | −0.0285405581 |
| TLT | 100.680000 | 100.824600 | 111.635550 | Không | −0.0968414627 |
| XLE | 43.459999 | 44.297700 | 40.308200 | Không | 0.0989748994 |

Số quyết định: DIA là mã **duy nhất** đạt cả hai điều kiện (332.059998 > 331.444399 > 324.673699), điểm 2.085386%. XLE có điểm cao hơn (9.897490%) nhưng bị loại vì close 43.459999 < SMA50 44.297700. Không có hòa điểm cần phá theo chữ cái.

**Kết luận tín hiệu: DIA — đúng.**

## 2. Giao dịch DIA

Giá trong sổ khớp giá mở cửa trong `qual_prices.csv` (làm tròn 6 chữ số thập phân): 2022-12-30 open 330.6199951171875; 2023-01-09 open 337.69000244140625.

| Hạng mục | Tính lại | Sổ ghi | Khớp |
|---|---|---|:---:|
| Giá trị mua | 60 × 330.619995 = 19.837,199700 | — | — |
| Phí vào 5bp | 19.837,199700 × 0,0005 = 9,918600 → 9,92 | 9,92 | Có |
| Giá trị bán | 60 × 337.690002 = 20.261,400120 | — | — |
| Phí ra 5bp | 20.261,400120 × 0,0005 = 10,130700 → 10,13 | 10,13 | Có |
| Lãi gộp | 20.261,400120 − 19.837,199700 = 424,200420 → 424,20 | 424,20 | Có |
| Lãi ròng | 424,200420 − 9,918600 − 10,130700 = 404,151120 → 404,15 | 404,15 | Có |

Phí đúng 5 điểm cơ bản mỗi chiều trên giá trị giao dịch; lãi ròng tính từ số chưa làm tròn hay từ phí đã làm tròn đều cho 404,15.

## Kết luận chung

**AGREE** — Tín hiệu DIA ngày 2022-12-30 đúng theo luật T1, và toàn bộ số học giao dịch (phí vào 9,92; phí ra 10,13; gộp 424,20; ròng 404,15) đúng.
