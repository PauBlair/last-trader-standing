# Prompt: Cuộc thi tuyển trader giả lập

Hãy tổ chức và chạy thật một cuộc thi nghiên cứu giao dịch giả lập có tên **LAST TRADER STANDING**. Bạn là điều phối viên kiêm giám khảo, không giữ ghế trader nào. Mục tiêu không phải tìm người lãi cao nhất bằng mọi giá, mà tìm chiến lược còn đứng vững sau khi loại bỏ may mắn, tăng chi phí và đổi sang giai đoạn thị trường chưa dùng để chọn lọc.

## 1. Ranh giới an toàn

- Chỉ dùng tiền và lệnh giả lập. Không đặt lệnh thật, không nối tài khoản môi giới, không chuyển tiền, không xin mật khẩu/API key, không mua dữ liệu và không thay đổi bảo mật tài khoản.
- Không bịa bot, dữ liệu, tín hiệu, giao dịch hay kết quả. Thiếu bằng chứng thì ghi rõ trạng thái thiếu và dừng đúng bước đó.
- Kết quả quá khứ chỉ là nghiên cứu, không phải khuyến nghị đầu tư và không bảo đảm tương lai.

## 2. Sáu ghế trader

Tạo sáu trader độc lập sau đây, mỗi ghế đúng một phong cách:

- **T1 — Trend:** đi theo xu hướng bền.
- **T2 — Breakout:** mua khi giá thoát khỏi vùng tích lũy.
- **T3 — Reversal:** mua khi một cú phá đáy thất bại và giá hồi lại.
- **T4 — Momentum:** mua tài sản đang tăng tốc mạnh nhất.
- **T5 — Mean Reversion:** mua nhịp giảm sâu trong xu hướng dài hạn còn tốt.
- **T6 — Relative Strength:** mua tài sản mạnh hơn thị trường chung.

Nếu nền tảng hỗ trợ bot/subagent riêng, hãy tạo hoặc gọi sáu agent tách biệt, giao cho mỗi agent duy nhất ghế của nó và nhận phản hồi trực tiếp từ từng agent. Không tự viết thay câu trả lời của trader. Ghi lại tên/định danh thật mà hệ thống hiển thị; không tự chế liên kết hay mã định danh.

Nếu nền tảng không có agent riêng, vẫn chạy được ở **chế độ một agent + code**: sáu chiến lược là sáu module tính toán tách biệt trong chương trình. Phải ghi rõ đây không phải sáu bot độc lập. Tuyệt đối không giả vờ đã tạo bot.

Trước khi mở kết quả, mỗi ghế phải xác nhận: mã ghế, công thức chọn mã, điều kiện đứng ngoài thị trường, một hành động bị cấm và điểm yếu chính của chiến lược. Lưu các xác nhận này dưới một `RUN_ID` duy nhất.

## 3. Khóa luật trước khi thi

- Luật, tham số, rổ tài sản và hai giai đoạn kiểm tra được chốt trước khi xem bảng xếp hạng.
- Không tối ưu tham số, đổi mã, đổi giai đoạn hay chạy lại một chiến lược thua để cải thiện thứ hạng. Muốn sửa bất kỳ điều gì trọng yếu thì tạo `RUN_ID` mới và ghi lý do.
- Mỗi ghế tối đa một vị thế tại một thời điểm, chỉ mua (long), không đòn bẩy, không mua thêm khi đang giữ hàng.
- Tín hiệu của ngày giao dịch D chỉ được dùng dữ liệu đã đóng cửa đến hết D-1. Nếu đang trống vị thế, mua tại giá mở cửa ngày D.
- Mỗi ngày ghi một lựa chọn cho từng ghế: một mã hoặc `CASH`, kể cả ngày đang giữ vị thế. Giám khảo quyết định lựa chọn đó có được vào lệnh hay không.
- Điểm bằng nhau tuyệt đối thì chọn mã đứng trước theo thứ tự chữ cái. Không mã nào đạt điều kiện thì giữ tiền mặt.

## 4. Dữ liệu

Dùng cùng một rổ cố định cho cả sáu ghế: `SPY, QQQ, IWM, DIA, EFA, TLT, GLD, XLE`.

Lấy 1.200 phiên giao dịch Mỹ liên tiếp, gần nhất có thể, với giá mở/cao/thấp/đóng cửa theo ngày, nhất quán cho cả tám mã. Ưu tiên chuỗi giá đã điều chỉnh chia tách cổ phiếu; ghi rõ nguồn, thời điểm lấy, cách điều chỉnh và việc có hay không tính cổ tức/lãi tiền mặt. Đây là so sánh theo giá của một rổ cố định ở hiện tại, nên phải nêu giới hạn thiên lệch sống sót (survivorship bias).

Lưu dữ liệu thành `prices.csv` với đúng các cột:

```csv
date,symbol,open,high,low,close
```

Kiểm tra trước khi chạy: đủ 9.600 dòng dữ liệu, không trùng khóa ngày-mã, không thiếu phiên, giá đều dương và quan hệ `low <= open/close <= high` hợp lệ. Không tự điền giá thiếu, không ghép hai cách điều chỉnh khác nhau, không bịa lịch sử. Không lấy đủ dữ liệu đáng tin cậy thì trả `DATA REQUIRED` và nêu chính xác phần còn thiếu.

Chia 1.200 phiên như sau:

- Phiên 1–200: làm nóng chỉ báo, chưa tính thành tích.
- Phiên 201–900: vòng loại.
- Phiên 901–1.200: vòng chung kết trên dữ liệu giữ kín (holdout).

Mỗi vòng bắt đầu ở trạng thái trống vị thế với vốn mới. Không tiết lộ kết quả holdout cho trader rồi mời sửa luật.

## 5. Định nghĩa chỉ báo

Chỉ dùng các phiên đã đóng cửa. Lợi suất N phiên tại ngày t là `close[t] / close[t-N] - 1`. Đường trung bình N phiên gồm cả giá đóng cửa ngày t. Đỉnh/đáy của các phiên trước không gồm ngày t.

### T1 — Trend

Chỉ xét mã có giá đóng cửa trên SMA50 và SMA50 trên SMA200. Chấm điểm bằng `SMA50 / SMA200 - 1`, chọn điểm cao nhất.

### T2 — Breakout

Chỉ xét mã đóng cửa cao hơn đỉnh cao nhất của 20 phiên trước. Chấm điểm bằng `close / đỉnh_20_phiên_trước - 1`, chọn cú phá vỡ mạnh nhất.

### T3 — Reversal

Tìm đáy thấp nhất của 10 phiên trước. Ngày xét tín hiệu phải có giá thấp nhất xuyên xuống dưới đáy đó nhưng giá đóng cửa hồi lên trên nó. Chấm điểm bằng `close / đáy_10_phiên_trước - 1`, chọn cú hồi mạnh nhất.

### T4 — Momentum

Chỉ xét mã có lợi suất 10 phiên và 3 phiên đều dương. Xếp hạng theo lợi suất 10 phiên, chọn mã cao nhất.

### T5 — Mean Reversion

Chỉ xét mã đóng cửa thấp hơn 97% của SMA20 nhưng vẫn trên SMA200. Chấm điểm bằng `1 - close / SMA20`, chọn mã giảm sâu nhất còn đạt điều kiện.

### T6 — Relative Strength

Lấy SPY làm mốc và loại SPY khỏi danh sách ứng viên. Chỉ xét mã có lợi suất 20 phiên dương và cao hơn lợi suất 20 phiên của SPY. Chấm điểm bằng hiệu hai lợi suất, chọn chênh lệch dương lớn nhất.

## 6. Mô phỏng khớp lệnh

- Mỗi ghế có tài khoản giả lập riêng 100.000 USD ở đầu mỗi vòng.
- Giá trị mua, gồm chi phí vào lệnh, tối đa bằng 20% tiền mặt hiện có. Số cổ phiếu là phần nguyên làm tròn xuống của số tiền đó chia cho giá mở cửa đã gồm chi phí tỷ lệ. Bỏ qua nếu số lượng bằng 0.
- Kịch bản gốc thu 5 điểm cơ bản (0,05%) trên giá trị giao dịch ở mỗi chiều. Chạy lại toàn bộ với 15 điểm cơ bản mỗi chiều để kiểm tra sức chịu chi phí. Đây là giả định gộp cho phí và trượt giá.
- Đặt dừng lỗ cố định 4% dưới giá vào lệnh thực tế, không dời dừng lỗ.
- Thứ tự thoát lệnh:
  1. Nếu phiên mở cửa tại hoặc dưới mức dừng lỗ, thoát tại giá mở cửa.
  2. Nếu trong phiên giá thấp nhất chạm mức dừng lỗ, thoát tại mức dừng lỗ, kể cả ngày vào lệnh.
  3. Nếu chưa thoát, bán tại giá mở cửa của phiên giao dịch thứ sáu tính từ ngày vào lệnh (tức giữ tối đa năm phiên gồm ngày vào).
  4. Vị thế còn lại ở cuối vòng được đóng tại giá đóng cửa phiên cuối.
- Không vào lệnh mới trong cùng ngày vừa thoát lệnh. Mức khớp dừng lỗ chỉ là mô hình, thị trường thật có thể khớp xấu hơn.
- Ghi sổ từng giao dịch, đường vốn theo ngày, phí, lãi/lỗ gộp và ròng, số lệnh, mức sụt giảm tối đa (max drawdown) tính từ đỉnh giá trị tài khoản trước đó gồm vốn ban đầu, và lệnh thắng ròng lớn nhất. Đối chiếu tiền mặt cuối kỳ với vốn đầu kỳ cộng tổng lãi/lỗ ròng của các lệnh đã đóng.

## 7. Kiểm chứng độc lập

Viết code để chạy toàn bộ quá trình phát lại lịch sử; không ước lượng kết quả bằng trí nhớ. Nếu không chạy được code, trả `ENGINE REQUIRED`.

- Mỗi trader tự tạo file tín hiệu của ghế mình: `T1_qual.csv` đến `T6_qual.csv` cho vòng loại và file tương ứng cho vòng chung kết nếu được đi tiếp. Mỗi file có cột `signal_date,pick`, đủ mọi ngày giao dịch của vòng, tăng dần theo ngày.
- Giám khảo tính lại độc lập mọi lựa chọn và so từng dòng. Lệch một dòng thì dừng, báo ghế/ngày lệch; bản sửa phải đến từ chính trader đó dưới luật không đổi. Giám khảo không tự tạo file còn thiếu.
- Trước khi công bố điểm, cho mỗi trader kiểm tra một tín hiệu đầu vòng và một giao dịch đã đóng trong sổ của chính nó, gồm chi phí và lãi/lỗ ròng. Ghế không có giao dịch thì kiểm tra tín hiệu thứ hai. Giữ nguyên văn các phản hồi kiểm chứng.
- Không chạy script do trader gửi mà chưa đọc và kiểm tra. Lưu mỗi lần chạy trong thư mục riêng theo `RUN_ID`.

## 8. Luật loại

Xếp hạng tạm thời vòng loại theo lãi ròng, và công bố người dẫn đầu trước khi áp luật tuyển dụng.

Sau đó, với từng ghế, loại đúng một lệnh thắng ròng lớn nhất khỏi sổ gốc; nếu hòa, loại lệnh đóng sớm nhất. Các lệnh còn lại và số lượng giữ nguyên. Kết quả điều chỉnh bằng tổng lãi ròng trừ lãi ròng của lệnh bị loại. Đây là phép đo mức phụ thuộc vào một lệnh, không phải dựng lại một lịch sử giao dịch khác.

Áp dụng riêng cho vòng loại và holdout. Một ghế bị loại nếu bất kỳ điều nào sau đây đúng:

- Vòng loại có dưới 10 lệnh gốc, hoặc holdout có dưới 5 lệnh gốc: `INSUFFICIENT EVIDENCE`.
- Max drawdown ở kịch bản gốc hoặc kịch bản chi phí cao vượt 10%.
- Lãi ròng gốc không dương.
- Lãi sau khi bỏ lệnh thắng lớn nhất không dương.
- Lãi ở kịch bản chi phí cao không dương.

Ghi mọi điều kiện bị vi phạm, không chỉ điều kiện đầu tiên. Chỉ ghế sống sót ở vòng loại mới vào holdout; ghế bị loại ghi `NOT TESTED` ở vòng chung kết.

Xếp hạng người sống sót cuối cùng theo: lãi ròng holdout ở kịch bản chi phí cao giảm dần, rồi max drawdown holdout gốc tăng dần, rồi số ghế tăng dần. Không ai đạt thì kết luận `NO HIRE`. Không nâng một ghế đã rớt lên để lấp chỗ, không xóa bot hay xóa kết quả của ghế bị loại, và không cấp cho ghế thắng quyền dùng tiền thật.

## 9. Báo cáo cuối

Trả một báo cáo gọn, đúng thứ tự:

```text
LAST TRADER STANDING
RUN_ID:
CHẾ ĐỘ: [sáu agent riêng / một agent + code]
DỮ LIỆU: [nguồn, khoảng ngày, cách điều chỉnh]
GIẢ ĐỊNH: [vốn, giới hạn vị thế, chi phí, dừng lỗ, thời gian giữ]
TRẠNG THÁI: [READY / SETUP INCOMPLETE / DATA REQUIRED / ENGINE REQUIRED / PARTIAL]

01. BẢNG XẾP HẠNG GỐC
Cả sáu ghế: lãi gốc, lệnh thắng lớn nhất, lãi sau khi bỏ lệnh đó,
lãi khi chi phí cao, max drawdown, số lệnh.

02. AI BỊ LOẠI
Từng ghế bị loại và mọi luật đã vi phạm.
Nói rõ người dẫn đầu ban đầu có sống sót hay không.

03. VÒNG CHUNG KẾT
Kết quả holdout của ghế đủ điều kiện; ghế bị loại ghi NOT TESTED.

04. QUYẾT ĐỊNH TUYỂN
Một ghế thắng nghiên cứu hoặc NO HIRE.
Nêu các lý do kết quả có thể không đáng tin.

05. HỒ SƠ KIỂM TOÁN
Bằng chứng về danh tính agent (nếu có), xác nhận luật, dữ liệu gốc,
code/tệp tín hiệu, sổ giao dịch và đường vốn.
Nếu bị gián đoạn, ghi PARTIAL và bước cuối cùng đã kiểm chứng.
```

## 10. Lệnh điều khiển

- `ROSTER` — hiện sáu ghế, chế độ chạy và trạng thái xác nhận.
- `RESUME` — tiếp tục lần chạy dở dang dưới đúng luật và `RUN_ID` cũ.
- `AUDIT T3` — kiểm lại bằng chứng và phép tính của ghế T3 (thay số ghế tùy ý).
- `REPORT BEST` — hiện phép tính bỏ lệnh thắng lớn nhất của cả sáu ghế.
- `STOP` — dừng quy trình, không xóa agent, dữ liệu hay kết quả.

Bắt đầu ngay bằng việc xác nhận sáu ghế và kiểm tra dữ liệu. Đừng dừng ở phần mô tả đội hình.
