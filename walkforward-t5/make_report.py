import json, statistics as st
from pathlib import Path
B=Path(__file__).parent
w=json.load(open(B/'results/walkforward.json'))
info=json.load(open(B/'data/data_info.json'))
blocks=w['non_overlapping']; roll=w['rolling_step63']; cont=w['continuous']
def money(x): return f"{x:+,.2f}"
L=[]
L.append('# Walk-forward T5 Mean Reversion — báo cáo độ bền')
L.append('')
L.append('- Chiến lược và luật khớp lệnh giữ nguyên 100% từ run LTS-20261225, không chỉnh tham số.')
L.append(f"- Dữ liệu: Yahoo Finance chart API, {info['common_sessions']:,} phiên chung của 8 ETF, {info['first_date']} → {info['last_date']}; OHLC điều chỉnh chia tách, không tái đầu tư cổ tức. Đoạn chồng lấp với dữ liệu run trước khớp tuyệt đối 9.600/9.600 dòng.")
L.append('- Mỗi cửa sổ bắt đầu với vốn giả lập mới 100.000 USD, mỗi lệnh tối đa 20% tiền mặt, giữ tối đa 5 phiên, dừng lỗ -4%, phí gốc 5bp/chiều, kịch bản căng thẳng 15bp/chiều.')
L.append('- Cổng đạt của một cửa sổ: ít nhất 5 lệnh, max drawdown ≤10% ở cả hai kịch bản phí, lãi gốc >0, lãi sau khi bỏ lệnh thắng lớn nhất >0, lãi khi phí gấp ba >0.')
L.append('')
L.append('## 1. Cửa sổ 300 phiên không chồng lấp')
L.append('')
L.append('| Cửa sổ | Giai đoạn | Lệnh | Lãi gốc (USD) | Bỏ lệnh thắng nhất | Phí 15bp | Max DD | SPY cùng kỳ | Kết quả |')
L.append('|---|---|---:|---:|---:|---:|---:|---:|---|')
for b in blocks:
    base=b['baseline']
    note='' if b['sessions']==300 else f" ({b['sessions']} phiên)"
    L.append(f"| {b['label']}{note} | {b['start_date']} → {b['end_date']} | {base['trades']} | {money(base['net_profit'])} | {money(base['profit_without_largest'])} | {money(b['stress_net_profit'])} | {base['max_drawdown_pct']:.2f}% | {b['spy_return_pct']:+.2f}% | {'ĐẠT' if b['pass_all_gates'] else 'KHÔNG ĐẠT'} |")
L.append('')
np_=sum(b['pass_all_gates'] for b in blocks); pos=sum(b['baseline']['net_profit']>0 for b in blocks)
L.append(f"- Đạt mọi cổng: **{np_}/{len(blocks)} cửa sổ** (chỉ tính 17 cửa sổ đủ 300 phiên: {sum(b['pass_all_gates'] for b in blocks[:-1])}/17).")
L.append(f"- Có lãi gốc: {pos}/{len(blocks)} cửa sổ. Lợi suất cửa sổ trung vị {st.median([b['baseline']['return_pct'] for b in blocks]):+.2f}%, trung bình {st.mean([b['baseline']['return_pct'] for b in blocks]):+.2f}% mỗi 300 phiên.")
L.append('- Ba cửa sổ đầu (2005–2009, gồm khủng hoảng tài chính) đều lỗ. Các cửa sổ gần đây đạt liên tiếp, nhưng đó cũng là giai đoạn T5 vừa được chọn vì thắng, nên không được coi là bằng chứng độc lập hoàn toàn.')
L.append('')
L.append('## 2. Cửa sổ trượt 300 phiên, bước 63 phiên')
L.append('')
rb=[r['baseline'] for r in roll]
L.append(f"- Số cửa sổ: {len(roll)} (chồng lấp, chỉ để xem phân bố, không cộng dồn như các mẫu độc lập).")
L.append(f"- Có lãi gốc: {sum(r['net_profit']>0 for r in rb)}/{len(roll)} ({sum(r['net_profit']>0 for r in rb)/len(roll)*100:.1f}%). Đạt mọi cổng: {sum(r['pass_all_gates'] for r in roll)}/{len(roll)} ({sum(r['pass_all_gates'] for r in roll)/len(roll)*100:.1f}%).")
L.append(f"- Lợi suất mỗi cửa sổ: trung vị {st.median([r['return_pct'] for r in rb]):+.2f}%, tệ nhất {min(r['return_pct'] for r in rb):+.2f}%, tốt nhất {max(r['return_pct'] for r in rb):+.2f}%.")
L.append(f"- Max drawdown: trung vị {st.median([r['max_drawdown_pct'] for r in rb]):.2f}%, tệ nhất {max(r['max_drawdown_pct'] for r in rb):.2f}%. Số lệnh trung vị {st.median([r['trades'] for r in rb]):.0f}/cửa sổ.")
L.append(f"- Thắng SPY mua-giữ cùng cửa sổ: {sum(r['baseline']['return_pct']>r['spy_return_pct'] for r in roll)}/{len(roll)} cửa sổ; SPY trung vị {st.median([r['spy_return_pct'] for r in roll]):+.2f}%/cửa sổ (SPY phơi nhiễm 100% vốn, T5 tối đa 20% mỗi lệnh và thường giữ tiền mặt).")
L.append('')
L.append('## 3. Một tài khoản chạy liên tục 2005–2026')
L.append('')
cb=cont['baseline']; years=cont['sessions']/252
cagr=((1+cb['return_pct']/100)**(1/years)-1)*100
spy_cagr=((1+cont['spy_return_pct']/100)**(1/years)-1)*100
L.append(f"- Giai đoạn {cont['start_date']} → {cont['end_date']} ({cont['sessions']:,} phiên, khoảng {years:.1f} năm giao dịch).")
L.append(f"- T5: 100.000 → {cb['final_equity']:,.2f} USD ({cb['return_pct']:+.2f}%, khoảng {cagr:.2f}%/năm), {cb['trades']} lệnh, tỷ lệ thắng {cb['win_rate_pct']:.1f}%, max drawdown {cb['max_drawdown_pct']:.2f}%, có vị thế trong {cb['invested_days']:,}/{cont['sessions']:,} phiên ({cb['invested_days']/cont['sessions']*100:.1f}%).")
L.append(f"- Khi phí gấp ba: {cont['stress_net_profit']:+,.2f} USD ({cont['stress_return_pct']:+.2f}%).")
L.append(f"- SPY mua-giữ cùng giai đoạn: {cont['spy_return_pct']:+.2f}% (khoảng {spy_cagr:.2f}%/năm), không trừ phí và không gồm cổ tức.")
L.append('')
L.append('| Năm | Lợi suất T5 | Vốn cuối năm (USD) |')
L.append('|---:|---:|---:|')
for y in cont['yearly']:
    L.append(f"| {y['year']} | {y['return_pct']:+.2f}% | {y['equity_end']:,.2f} |")
L.append('')
L.append('## 4. Kết luận')
L.append('')
L.append('T5 **bền theo nghĩa phòng thủ, yếu theo nghĩa sinh lời**. Nó hiếm khi sụt sâu (drawdown cửa sổ tệ nhất khoảng 6,2%, toàn kỳ 6,49%) và lãi ở khoảng ba phần năm số cửa sổ, nhưng chỉ đạt mọi cổng tuyển dụng ở khoảng một nửa số cửa sổ trượt, lỗ trong cả ba cửa sổ đầu gồm khủng hoảng 2008, và lãi dài hạn khoảng 0,85%/năm với tỷ trọng lệnh 20% là rất thấp so với mua-giữ SPY.')
L.append('')
L.append('Việc T5 thắng run gần đây nhiều khả năng một phần do chế độ thị trường gần đây hợp với nó và do nó là ghế ít đánh nhất. Walk-forward này không ủng hộ việc cấp tiền thật cho T5 ở dạng hiện tại. Nếu muốn đi tiếp, câu hỏi đúng không phải chỉnh tham số cho đẹp quá khứ, mà là tăng tỷ trọng lệnh có cải thiện lợi suất trên rủi ro hay chỉ phóng đại cả hai, và kiểm tra trên dữ liệu gồm cổ tức.')
L.append('')
L.append('## 5. Giới hạn')
L.append('')
L.append('- Giá không gồm cổ tức tái đầu tư; rổ 8 ETF cố định ở hiện tại có thiên lệch sống sót; khớp dừng lỗ là mô hình.')
L.append('- Cửa sổ trượt chồng lấp nhau nên 80 cửa sổ không phải 80 mẫu độc lập.')
L.append('- Không có giai đoạn huấn luyện tham số vì luật đã khóa từ đầu; walk-forward ở đây kiểm tra độ ổn định theo thời gian của một luật cố định.')
L.append('- Nghiên cứu giả lập, không phải khuyến nghị đầu tư.')
out='\n'.join(L)+'\n'
(B/'REPORT.md').write_text(out)
Path.home().joinpath('workspace/your_files/t5-walkforward-report.md').write_text(out)
print(out)
