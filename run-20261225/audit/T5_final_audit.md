# Kiểm toán độc lập holdout — T5 Mean Reversion

- RUN_ID: `LTS-20261225`
- Nguồn dữ liệu duy nhất: `data/final_prices.csv` (9.592 dòng, 8 mã, 1.199 phiên từ 2022-03-16 đến 2026-12-23)
- Luật kiểm tra: tín hiệu cho ngày D dùng dữ liệu đến hết phiên t ngay trước D; chỉ xét mã có `close[t] < 0.97 × SMA20[t]` và `close[t] > SMA200[t]`; điểm `1 − close/SMA20`, cao nhất thắng, hòa theo thứ tự chữ cái, không mã nào đạt thì `CASH`. SMA gồm cả giá đóng cửa phiên t.
- Phương pháp: tính lại bằng code độc lập trực tiếp từ file CSV trên, không dùng engine/signal/ledger của lần chạy chính.

## 1) Tín hiệu đầu holdout 2025-10-16

2025-10-16 là phiên thứ 901 trong file; phiên t dùng để tính tín hiệu là 2025-10-15.

| Mã | close[t] | SMA20[t] | 0.97×SMA20 | SMA200[t] | close/SMA20 | Điểm | Đạt cả hai điều kiện? |
|---|---:|---:|---:|---:|---:|---:|:---|
| DIA | 462.709991 | 463.092499 | 449.199724 | 434.518050 | 0.999174 | 0.000826 | Không — close không dưới 97% SMA20 |
| EFA | 93.849998 | 93.537001 | 90.730891 | 86.045400 | 1.003346 | −0.003346 | Không — close không dưới 97% SMA20 |
| GLD | 387.390015 | 358.063499 | 347.321594 | 299.063100 | 1.081903 | −0.081903 | Không — close không dưới 97% SMA20 |
| IWM | 250.330002 | 243.872500 | 236.556325 | 217.681750 | 1.026479 | −0.026479 | Không — close không dưới 97% SMA20 |
| QQQ | 602.219971 | 600.900998 | 582.873968 | 530.776700 | 1.002195 | −0.002195 | Không — close không dưới 97% SMA20 |
| SPY | 665.169983 | 665.108997 | 645.155727 | 604.193100 | 1.000092 | −0.000092 | Không — close không dưới 97% SMA20 |
| TLT | 90.660004 | 89.465001 | 86.781051 | 87.971050 | 1.013357 | −0.013357 | Không — close không dưới 97% SMA20 |
| XLE | 43.160000 | 44.368750 | 43.037687 | 43.498075 | 0.972757 | 0.027243 | Không — close vẫn trên 97% SMA20 và dưới SMA200 |

Không mã nào đạt điều kiện, nên lựa chọn đúng là **CASH**. Mã gần nhất là XLE nhưng trượt cả hai điều kiện.

**Kết luận mục 1: AGREE — tín hiệu 2025-10-16 = CASH là đúng.**

## 2) Giao dịch đầu tiên: 54 GLD, 2025-10-30 → 2025-11-06

Kiểm tra phụ trợ: tín hiệu cho ngày 2025-10-30 (t = 2025-10-29) chọn GLD — mã duy nhất đạt điều kiện, với close 363.000000 < 0.97×SMA20 = 363.265001 và trên SMA200 = 305.828999, điểm 0.030708. Giá mua 365.089996 khớp giá mở cửa GLD ngày 2025-10-30 trong file; giá bán 367.160004 khớp giá mở cửa GLD ngày 2025-11-06, là phiên thứ sáu tính từ ngày vào lệnh. Số lượng 54 cũng khớp giới hạn 20% của 100.000 USD: `floor(20.000 / (365.089996 × 1,0005)) = floor(54,7536) = 54`.

Số học và phí 5 điểm cơ bản mỗi chiều (0,05% = 0,0005):

| Hạng mục | Phép tính | Kết quả | Làm tròn 2 số lẻ |
|---|---|---:|---:|
| Giá trị mua | 54 × 365.089996 | 19.714,859784 | 19.714,86 |
| Phí vào | 19.714,859784 × 0,0005 | 9,857430 | **9,86** |
| Giá trị bán | 54 × 367.160004 | 19.826,640216 | 19.826,64 |
| Phí ra | 19.826,640216 × 0,0005 | 9,913320 | **9,91** |
| Lãi gộp | 54 × (367.160004 − 365.089996) | 111,780432 | **111,78** |
| Lãi ròng | 111,780432 − 9,857430 − 9,913320 | 92,009682 | **92,01** |

Kiểm tra chéo bằng số đã làm tròn: 111,78 − 9,86 − 9,91 = 92,01. Khớp.

**Kết luận mục 2: AGREE — phí vào 9,86, phí ra 9,91, lãi gộp 111,78 và lãi ròng 92,01 đều đúng ở mức phí 5bp/chiều.**

## Kết luận chung

**AGREE** — Cả tín hiệu đầu holdout (2025-10-16 = CASH) và số học/phí của giao dịch GLD đầu tiên đều khớp với luật T5 và dữ liệu trong `final_prices.csv`.
