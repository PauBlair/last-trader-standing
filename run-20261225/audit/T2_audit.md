# Kiểm toán độc lập — T2 Breakout

- RUN_ID: `LTS-20261225`
- Nguồn duy nhất: `data/qual_prices.csv` (7.192 dòng, 899 phiên, 2022-03-16 đến 2025-10-14, 8 mã). Không đọc dữ liệu holdout hay ghế khác.
- Phương pháp: tính lại bằng code (Python, thư viện chuẩn `csv`).

## 1. Tín hiệu ngày 2022-12-30

Luật T2: tín hiệu ngày D dùng dữ liệu đến hết phiên t ngay trước D. Với D = 2022-12-30 thì t = 2022-12-29. Một mã đạt điều kiện khi `close[t]` cao hơn đỉnh `high` của 20 phiên trước t (2022-11-30 đến 2022-12-28); điểm = `close[t] / đỉnh_20 - 1`.

| Mã | close 2022-12-29 | Đỉnh high 20 phiên trước | Điểm | Đạt điều kiện |
|---|---:|---:|---:|:---:|
| DIA | 332.0600 | 348.2200 | -4.6407% | Không |
| EFA | 66.3200 | 68.7800 | -3.5766% | Không |
| GLD | 168.8500 | 170.6100 | -1.0316% | Không |
| IWM | 174.8500 | 189.2400 | -7.6041% | Không |
| QQQ | 266.4400 | 296.8800 | -10.2533% | Không |
| SPY | 383.4400 | 410.4900 | -6.5897% | Không |
| TLT | 100.6800 | 109.6800 | -8.2057% | Không |
| XLE | 43.4600 | 46.1250 | -5.7778% | Không |

Cả 8 mã đều đóng cửa dưới đỉnh 20 phiên trước, điểm cao nhất vẫn âm (GLD, -1.0316%). Không mã nào đạt điều kiện nên lựa chọn đúng luật là `CASH`.

**Kết luận mục 1: AGREE** — tín hiệu 2022-12-30 = CASH là đúng.

## 2. Giao dịch GLD

Kiểm tra số học và phí 5 điểm cơ bản (0,05% = 0,0005) mỗi chiều:

| Hạng mục | Phép tính | Kết quả | Làm tròn | Số được giao kiểm |
|---|---|---:|---:|---:|
| Giá trị mua | 115 × 172.860001 | 19,878.900115 | 19,878.90 | — |
| Phí vào | 19,878.900115 × 0.0005 | 9.939450 | 9.94 | 9.94 |
| Giá trị bán | 115 × 174.759995 | 20,097.399425 | 20,097.40 | — |
| Phí ra | 20,097.399425 × 0.0005 | 10.048700 | 10.05 | 10.05 |
| Lãi gộp | 20,097.399425 − 19,878.900115 | 218.499310 | 218.50 | 218.50 |
| Lãi ròng | 218.499310 − 9.939450 − 10.048700 | 198.511160 | 198.51 | 198.51 |

Kiểm tra chéo từ số đã làm tròn: 218.50 − 9.94 − 10.05 = 198.51, khớp.

**Kết luận mục 2: AGREE** — số lượng, giá, phí hai chiều, lãi gộp và lãi ròng đều khớp.

## Kết luận chung

**AGREE** — cả tín hiệu CASH ngày 2022-12-30 và giao dịch GLD (mua 2023-01-04, bán 2023-01-11) đều đúng luật T2 và đúng số học.
