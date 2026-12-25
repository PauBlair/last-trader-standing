# Kiểm toán độc lập ghế T4 (Momentum) — RUN_ID=LTS-20261225

- Nguồn dữ liệu duy nhất: `data/qual_prices.csv` (không đọc holdout hay ghế khác).
- Cách kiểm: code Python đọc CSV, với ngày tín hiệu D lấy phiên t ngay trước D, tính
  `ret10 = close[t]/close[t-10] - 1` và `ret3 = close[t]/close[t-3] - 1` cho cả 8 mã;
  chỉ giữ mã có cả hai lợi suất > 0, xếp theo ret10 giảm dần, hòa theo thứ tự chữ cái.
- Phí kiểm ở mức 5 điểm cơ bản (0,05% = 0,0005) trên giá trị giao dịch mỗi chiều.

## 1. Tín hiệu ngày 2022-12-30 = GLD?

Phiên t trước D là 2022-12-29; mốc t-10 là 2022-12-14, mốc t-3 là 2022-12-23.

| Mã | close 2022-12-29 | close 2022-12-14 | ret10 | close 2022-12-23 | ret3 | Đủ điều kiện |
|---|---:|---:|---:|---:|---:|---|
| DIA | 332.060000 | 340.220001 | -2.3984% | 331.929993 | +0.0392% | Không |
| EFA | 66.320000 | 67.730003 | -2.0818% | 65.889999 | +0.6526% | Không |
| GLD | 168.850006 | 168.100006 | **+0.4462%** | 167.259995 | **+0.9506%** | **Có** |
| IWM | 174.850006 | 180.190002 | -2.9635% | 174.389999 | +0.2638% | Không |
| QQQ | 266.440002 | 286.510010 | -7.0050% | 267.359985 | -0.3441% | Không |
| SPY | 383.440002 | 399.399994 | -3.9960% | 382.910004 | +0.1384% | Không |
| TLT | 100.680000 | 108.160004 | -6.9157% | 102.160004 | -1.4487% | Không |
| XLE | 43.459999 | 42.965000 | +1.1521% | 43.529999 | -0.1608% | Không |

Số quyết định: GLD là mã **duy nhất** thỏa cả ret10 > 0 và ret3 > 0. XLE có ret10 cao hơn
(+1.1521%) nhưng ret3 âm (-0.1608%) nên bị loại đúng luật. Không có hòa điểm cần xét chữ cái.

**Kết luận mục 1: ĐÚNG — tín hiệu 2022-12-30 là GLD.**

## 2. Giao dịch GLD: mua 118 @ 169.259995 (2022-12-30), bán @ 174.509995 (2023-01-09)

Giá khớp với giá mở cửa GLD trong dữ liệu: 2022-12-30 mở 169.259995, 2023-01-09 mở 174.509995
(làm tròn 6 chữ số thập phân).

| Hạng mục | Phép tính | Kết quả |
|---|---|---:|
| Giá trị mua | 118 × 169.259995 | 19,972.679410 |
| Phí vào 5bp | 19,972.679410 × 0.0005 | 9.986340 → **9.99** |
| Giá trị bán | 118 × 174.509995 | 20,592.179410 |
| Phí ra 5bp | 20,592.179410 × 0.0005 | 10.296090 → **10.30** |
| Lãi gộp | 118 × (174.509995 − 169.259995) = 118 × 5.25 | **619.50** |
| Lãi ròng (phí đã làm tròn xu) | 619.50 − 9.99 − 10.30 | **599.21** |

Kiểm phụ số lượng: trần 20% của 100,000 USD là 20,000; 20,000 / (169.259995 × 1.0005) ≈ 118.10,
làm tròn xuống được 118 cổ phiếu — khớp.

Lưu ý làm tròn: nếu giữ phí chưa làm tròn trong phép tính, lãi ròng là
619.50 − 9.986340 − 10.296090 = 599.217571, làm tròn thành 599.22. Con số 599.21 đã báo cáo
nhất quán với cách trình bày phí làm tròn đến xu (9.99 và 10.30) rồi mới trừ; chênh lệch chỉ là
1 xu do thứ tự làm tròn, không phải sai số học hay sai mức phí.

**Kết luận mục 2: ĐÚNG ở độ chính xác xu đã báo cáo — phí 5bp/chiều, gộp 619.50, ròng 599.21
(599.22 nếu không làm tròn phí trung gian).**

## Kết luận chung

**AGREE** — Tín hiệu GLD ngày 2022-12-30 đúng luật T4 và là mã đủ điều kiện duy nhất;
số học giao dịch và phí 5bp mỗi chiều đúng, với lưu ý 1 xu do làm tròn phí như trên.
