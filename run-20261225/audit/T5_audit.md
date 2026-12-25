# Audit độc lập — T5 Mean Reversion

- RUN_ID: `LTS-20261225`
- Nguồn duy nhất: `data/qual_prices.csv` (7.192 dòng, 899 phiên 2022-03-16 → 2025-10-14, 8 mã DIA/EFA/GLD/IWM/QQQ/SPY/TLT/XLE). Không đọc dữ liệu holdout hay ghế khác.
- Phương pháp: tính lại bằng code (Python, thư viện chuẩn) từ giá đóng cửa trong file trên.

## 1. Tín hiệu ngày 2022-12-30

Ngày giao dịch D = 2022-12-30, nên phiên tín hiệu t là phiên liền trước: **2022-12-29** (đúng 200 phiên dữ liệu tính đến t, vừa đủ SMA200). Luật T5: chỉ xét mã có `close[t] < 0.97 × SMA20[t]` **và** `close[t] > SMA200[t]`; điểm `1 − close/SMA20`, chọn cao nhất, không có mã đạt thì CASH.

| Mã | close[t] | SMA20[t] | 0.97×SMA20 | SMA200[t] | Đạt cả hai điều kiện? |
|---|---:|---:|---:|---:|---|
| DIA | 332.060000 | 335.244000 | 325.186679 | 324.673699 | Không — close không thấp hơn 0.97×SMA20 |
| EFA | 66.320000 | 66.467000 | 64.472990 | 64.869100 | Không — close không thấp hơn 0.97×SMA20 |
| GLD | 168.850006 | 167.113499 | 162.100094 | 166.321650 | Không — close không thấp hơn 0.97×SMA20 |
| IWM | 174.850006 | 177.835500 | 172.500435 | 183.030800 | Không — close không thấp hơn 0.97×SMA20 |
| QQQ | 266.440002 | 277.543501 | 269.217196 | 299.949000 | Không — qua điều kiện giảm sâu nhưng close ≤ SMA200 |
| SPY | 383.440002 | 390.776500 | 379.053205 | 400.184901 | Không — close không thấp hơn 0.97×SMA20 |
| TLT | 100.680000 | 105.349000 | 102.188530 | 111.635550 | Không — qua điều kiện giảm sâu nhưng close ≤ SMA200 |
| XLE | 43.459999 | 43.015500 | 41.725035 | 40.308200 | Không — close không thấp hơn 0.97×SMA20 |

Không mã nào đạt đồng thời hai điều kiện, nên lựa chọn đúng là **CASH**. Khẳng định được kiểm chứng: **đúng**.

## 2. Giao dịch XLE 2023-02-03 → 2023-02-10

Giá khớp đối chiếu với file dữ liệu: XLE mở cửa 2023-02-03 = 43.255001 và mở cửa 2023-02-10 = 44.125, khớp giá mua/bán được nêu. (Mức dừng lỗ 4% dưới giá vào là 41.524801; giá thấp nhất trong các phiên giữ hàng 2023-02-03 → 2023-02-09 là 42.259998, không chạm dừng lỗ; bán tại mở cửa phiên thứ sáu tính từ ngày vào là khớp luật giữ tối đa năm phiên.)

Kiểm số học với 462 cổ phiếu, phí 5 điểm cơ bản (0,05%) mỗi chiều:

| Hạng mục | Phép tính | Kết quả |
|---|---|---:|
| Giá trị mua | 462 × 43.255001 | 19.983,81 USD |
| Phí vào (5 bp) | 19.983,810462 × 0,0005 = 9,991905 | **9,99 USD** |
| Giá trị bán | 462 × 44.125 | 20.385,75 USD |
| Phí ra (5 bp) | 20.385,75 × 0,0005 = 10,192875 | **10,19 USD** |
| Lãi gộp | 462 × (44.125 − 43.255001) = 401,939538 | **401,94 USD** |
| Lãi ròng | 401,94 − 9,99 − 10,19 | **381,76 USD** |

Lưu ý làm tròn: các khoản tiền được làm tròn đến cent theo từng hạng mục rồi mới cộng/trừ, cho lãi ròng 381,76 USD. Nếu giữ nguyên số chưa làm tròn đến bước cuối (401,939538 − 9,991905 − 10,192875 = 381,754758) rồi mới làm tròn thì được 381,75 USD — chênh 1 cent thuần túy do thứ tự làm tròn, không phải sai số học hay sai mức phí.

## Kết luận

**AGREE** — Tín hiệu 2022-12-30 = CASH là đúng theo luật T5; giao dịch XLE khớp giá trong dữ liệu, phí 5 bp/chiều đúng (9,99 và 10,19 USD), lãi gộp 401,94 USD và lãi ròng 381,76 USD đúng theo cách làm tròn từng hạng mục đến cent (chênh 1 cent so với làm tròn ở bước cuối).
