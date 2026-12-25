# Kiểm toán độc lập holdout — T2 Breakout

- RUN_ID: `LTS-20261225`
- Nguồn dữ liệu duy nhất: `data/final_prices.csv`
- Phương pháp: tính lại bằng code từ CSV, không dùng sổ giao dịch hay file tín hiệu để đối chiếu ngược.

## 1. Tín hiệu đầu holdout, ngày D = 2025-10-16

Tín hiệu dùng dữ liệu đến hết phiên t = 2025-10-15. Đỉnh 20 phiên là `high` cao nhất trong 20 phiên trước t, từ 2025-09-17 đến 2025-10-14. Điều kiện: `close[t] > đỉnh 20 phiên`; điểm = `close[t] / đỉnh − 1`.

| Mã | close 2025-10-15 | Đỉnh high 20 phiên trước | Ngày đạt đỉnh | Điểm | Đạt điều kiện |
|---|---:|---:|---|---:|---|
| DIA | 462.709991 | 470.380005 | 2025-10-03 | −1.6306% | Không |
| EFA | 93.849998 | 95.529999 | 2025-10-06 | −1.7586% | Không |
| GLD | 387.390015 | 382.380005 | 2025-10-14 | **+1.3102%** | **Có** |
| IWM | 250.330002 | 249.600006 | 2025-10-14 | +0.2925% | Có |
| QQQ | 602.219971 | 613.179993 | 2025-10-10 | −1.7874% | Không |
| SPY | 665.169983 | 673.950012 | 2025-10-10 | −1.3028% | Không |
| TLT | 90.660004 | 91.040001 | 2025-09-17 | −0.4174% | Không |
| XLE | 43.160000 | 46.455002 | 2025-09-26 | −7.0929% | Không |

Chỉ GLD và IWM đạt điều kiện. GLD có điểm cao hơn (+1.3102% so với +0.2925%), không có hòa điểm, nên lựa chọn **GLD là đúng**.

## 2. Giao dịch đầu tiên

Giá GLD trong CSV: mở cửa 2025-10-16 = 391.149994; mở cửa 2025-10-22 = 372.750000.

- Số lượng: 20% của 100.000 USD = 20.000 USD; giá vào gồm phí 5bp là 391.149994 × 1,0005 = 391.345569 USD/cổ phiếu; làm tròn xuống được **51 cổ phiếu**. Khớp.
- Giá trị mua: 51 × 391.149994 = 19.948,65 USD.
- Phí vào 5bp: 19.948,649694 × 0,0005 = 9,974325 USD → **9,97 USD**. Khớp.
- Dừng lỗ: 391.149994 × 0,96 = **375.503994 USD**. Khớp.
- Trước ngày bán, giá thấp nhất của GLD các phiên 2025-10-16, 17, 20, 21 lần lượt là 390.400, 385.220, 394.200 và 375.650 USD — đều trên dừng lỗ 375.504 USD, nên chưa bị chạm dừng lỗ trong phiên. Riêng 2025-10-21, giá thấp nhất 375.650 USD chỉ cao hơn dừng lỗ khoảng 0,146 USD.
- Ngày 2025-10-22, giá mở cửa 372,75 USD **thấp hơn dừng lỗ 375.503994 USD** đúng 2,753994 USD. Vì vậy thoát tại giá mở cửa do **gap qua dừng lỗ** là đúng thứ tự luật.
- Giá trị bán: 51 × 372,75 = 19.010,25 USD.
- Phí ra 5bp: 19.010,25 × 0,0005 = 9,505125 USD → **9,51 USD**. Khớp.
- Lãi/lỗ gộp: 51 × (372,75 − 391.149994) = −938,399694 USD → **−938,40 USD**. Khớp.
- Lãi/lỗ ròng: −938,399694 − 9,974325 − 9,505125 = −957,879144 USD → **−957,88 USD** khi làm tròn hai chữ số thập phân. Con số được giao kiểm toán là −957,87 USD, lệch **0,01 USD**.

## Kết luận

**DISAGREE** — chỉ ở một điểm số học nhỏ: lãi ròng đúng theo làm tròn là **−957,88 USD**, không phải −957,87 USD. Tín hiệu GLD, số lượng 51, giá vào/ra, phí hai chiều, mức dừng lỗ và lý do gap qua dừng lỗ đều khớp.
