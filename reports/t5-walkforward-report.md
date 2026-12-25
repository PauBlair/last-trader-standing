# Walk-forward T5 Mean Reversion — báo cáo độ bền

- Chiến lược và luật khớp lệnh giữ nguyên 100% từ run LTS-20261225, không chỉnh tham số.
- Dữ liệu: Yahoo Finance chart API, 5,530 phiên chung của 8 ETF, 2005-01-03 → 2026-12-24; OHLC điều chỉnh chia tách, không tái đầu tư cổ tức. Đoạn chồng lấp với dữ liệu run trước khớp tuyệt đối 9.600/9.600 dòng.
- Mỗi cửa sổ bắt đầu với vốn giả lập mới 100.000 USD, mỗi lệnh tối đa 20% tiền mặt, giữ tối đa 5 phiên, dừng lỗ -4%, phí gốc 5bp/chiều, kịch bản căng thẳng 15bp/chiều.
- Cổng đạt của một cửa sổ: ít nhất 5 lệnh, max drawdown ≤10% ở cả hai kịch bản phí, lãi gốc >0, lãi sau khi bỏ lệnh thắng lớn nhất >0, lãi khi phí gấp ba >0.

## 1. Cửa sổ 300 phiên không chồng lấp

| Cửa sổ | Giai đoạn | Lệnh | Lãi gốc (USD) | Bỏ lệnh thắng nhất | Phí 15bp | Max DD | SPY cùng kỳ | Kết quả |
|---|---|---:|---:|---:|---:|---:|---:|---|
| W01 | 2005-10-18 → 2006-12-26 | 16 | -2,251.34 | -3,550.30 | -2,872.22 | 2.96% | +19.03% | KHÔNG ĐẠT |
| W02 | 2006-12-27 → 2008-03-07 | 16 | -242.95 | -1,203.46 | -879.83 | 1.89% | -8.57% | KHÔNG ĐẠT |
| W03 | 2008-03-10 → 2009-05-15 | 19 | -596.54 | -1,396.23 | -1,338.02 | 3.61% | -31.68% | KHÔNG ĐẠT |
| W04 | 2009-05-18 → 2010-07-26 | 20 | +2,386.69 | +779.52 | +1,571.75 | 3.02% | +24.58% | ĐẠT |
| W05 | 2010-07-27 → 2011-09-30 | 19 | +1,846.56 | +267.84 | +1,073.07 | 3.19% | +0.87% | ĐẠT |
| W06 | 2011-10-03 → 2012-12-11 | 17 | +3,089.56 | +2,077.45 | +2,386.66 | 1.15% | +27.51% | ĐẠT |
| W07 | 2012-12-12 → 2014-02-21 | 8 | +825.43 | +213.88 | +506.10 | 0.51% | +27.70% | ĐẠT |
| W08 | 2014-02-24 → 2015-05-01 | 15 | +3,559.98 | +2,051.41 | +2,937.29 | 1.33% | +14.35% | ĐẠT |
| W09 | 2015-05-04 → 2016-07-11 | 7 | -1,153.67 | -1,678.39 | -1,418.63 | 2.19% | +1.03% | KHÔNG ĐẠT |
| W10 | 2016-07-12 → 2017-09-18 | 5 | +578.51 | -314.55 | +376.74 | 0.65% | +16.40% | KHÔNG ĐẠT |
| W11 | 2017-09-19 → 2018-11-26 | 10 | -692.73 | -1,322.17 | -1,094.17 | 1.63% | +7.00% | KHÔNG ĐẠT |
| W12 | 2018-11-27 → 2020-02-06 | 7 | +1,160.33 | +519.78 | +874.54 | 1.04% | +25.40% | ĐẠT |
| W13 | 2020-02-07 → 2021-04-16 | 22 | +1,224.77 | -437.81 | +340.43 | 5.81% | +25.37% | KHÔNG ĐẠT |
| W14 | 2021-04-19 → 2022-06-24 | 22 | -488.19 | -1,554.88 | -1,367.20 | 3.56% | -6.29% | KHÔNG ĐẠT |
| W15 | 2022-06-27 → 2023-09-05 | 14 | +1,541.91 | +177.38 | +964.90 | 2.54% | +14.88% | ĐẠT |
| W16 | 2023-09-06 → 2024-11-12 | 15 | +3,908.17 | +2,832.10 | +3,297.35 | 1.28% | +33.12% | ĐẠT |
| W17 | 2024-11-13 → 2026-01-27 | 12 | +1,317.89 | +127.58 | +845.50 | 2.20% | +16.43% | ĐẠT |
| W18 (230 phiên) | 2026-01-28 → 2026-12-24 | 25 | +1,778.42 | +634.36 | +728.10 | 2.53% | +6.19% | ĐẠT |

- Đạt mọi cổng: **10/18 cửa sổ** (chỉ tính 17 cửa sổ đủ 300 phiên: 9/17).
- Có lãi gốc: 12/18 cửa sổ. Lợi suất cửa sổ trung vị +1.19%, trung bình +0.99% mỗi 300 phiên.
- Ba cửa sổ đầu (2005–2009, gồm khủng hoảng tài chính) đều lỗ. Các cửa sổ gần đây đạt liên tiếp, nhưng đó cũng là giai đoạn T5 vừa được chọn vì thắng, nên không được coi là bằng chứng độc lập hoàn toàn.

## 2. Cửa sổ trượt 300 phiên, bước 63 phiên

- Số cửa sổ: 80 (chồng lấp, chỉ để xem phân bố, không cộng dồn như các mẫu độc lập).
- Có lãi gốc: 50/80 (62.5%). Đạt mọi cổng: 40/80 (50.0%).
- Lợi suất mỗi cửa sổ: trung vị +1.01%, tệ nhất -4.31%, tốt nhất +9.77%.
- Max drawdown: trung vị 2.21%, tệ nhất 6.17%. Số lệnh trung vị 15/cửa sổ.
- Thắng SPY mua-giữ cùng cửa sổ: 16/80 cửa sổ; SPY trung vị +14.43%/cửa sổ (SPY phơi nhiễm 100% vốn, T5 tối đa 20% mỗi lệnh và thường giữ tiền mặt).

## 3. Một tài khoản chạy liên tục 2005–2026

- Giai đoạn 2005-10-18 → 2026-12-24 (5,330 phiên, khoảng 21.2 năm giao dịch).
- T5: 100.000 → 119,689.08 USD (+19.69%, khoảng 0.85%/năm), 267 lệnh, tỷ lệ thắng 56.2%, max drawdown 6.49%, có vị thế trong 1,435/5,330 phiên (26.9%).
- Khi phí gấp ba: +7,570.88 USD (+7.57%).
- SPY mua-giữ cùng giai đoạn: +522.36% (khoảng 9.03%/năm), không trừ phí và không gồm cổ tức.

| Năm | Lợi suất T5 | Vốn cuối năm (USD) |
|---:|---:|---:|
| 2005 | -1.01% | 98,991.56 |
| 2006 | -1.26% | 97,748.66 |
| 2007 | +0.52% | 98,260.52 |
| 2008 | -2.02% | 96,273.89 |
| 2009 | +4.44% | 100,547.25 |
| 2010 | -0.30% | 100,247.25 |
| 2011 | +2.49% | 102,746.76 |
| 2012 | +2.39% | 105,199.64 |
| 2013 | +0.78% | 106,022.11 |
| 2014 | +2.60% | 108,777.92 |
| 2015 | -0.81% | 107,901.71 |
| 2016 | +1.52% | 109,539.17 |
| 2017 | +0.02% | 109,559.21 |
| 2018 | -0.98% | 108,480.30 |
| 2019 | +0.52% | 109,043.36 |
| 2020 | -1.57% | 107,331.58 |
| 2021 | +5.01% | 112,712.82 |
| 2022 | -2.53% | 109,864.24 |
| 2023 | +3.04% | 113,207.35 |
| 2024 | +2.82% | 116,394.61 |
| 2025 | +1.06% | 117,623.09 |
| 2026 | +1.76% | 119,689.08 |

## 4. Kết luận

T5 **bền theo nghĩa phòng thủ, yếu theo nghĩa sinh lời**. Nó hiếm khi sụt sâu (drawdown cửa sổ tệ nhất khoảng 6,2%, toàn kỳ 6,49%) và lãi ở khoảng ba phần năm số cửa sổ, nhưng chỉ đạt mọi cổng tuyển dụng ở khoảng một nửa số cửa sổ trượt, lỗ trong cả ba cửa sổ đầu gồm khủng hoảng 2008, và lãi dài hạn khoảng 0,85%/năm với tỷ trọng lệnh 20% là rất thấp so với mua-giữ SPY.

Việc T5 thắng run gần đây nhiều khả năng một phần do chế độ thị trường gần đây hợp với nó và do nó là ghế ít đánh nhất. Walk-forward này không ủng hộ việc cấp tiền thật cho T5 ở dạng hiện tại. Nếu muốn đi tiếp, câu hỏi đúng không phải chỉnh tham số cho đẹp quá khứ, mà là tăng tỷ trọng lệnh có cải thiện lợi suất trên rủi ro hay chỉ phóng đại cả hai, và kiểm tra trên dữ liệu gồm cổ tức.

## 5. Giới hạn

- Giá không gồm cổ tức tái đầu tư; rổ 8 ETF cố định ở hiện tại có thiên lệch sống sót; khớp dừng lỗ là mô hình.
- Cửa sổ trượt chồng lấp nhau nên 80 cửa sổ không phải 80 mẫu độc lập.
- Không có giai đoạn huấn luyện tham số vì luật đã khóa từ đầu; walk-forward ở đây kiểm tra độ ổn định theo thời gian của một luật cố định.
- Nghiên cứu giả lập, không phải khuyến nghị đầu tư.
