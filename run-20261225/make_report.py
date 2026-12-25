import json
from pathlib import Path
import pandas as pd
B=Path(__file__).parent
q=json.load(open(B/'results/qualification.json'))
h=json.load(open(B/'results/holdout.json'))
info=json.load(open(B/'data/data_info.json'))
df=pd.read_csv(B/'data/prices.csv',parse_dates=['date'])
dates=sorted(df.date.unique())
def spy_ret(start,end):
    s=df[df.symbol=='SPY'].sort_values('date').reset_index(drop=True)
    return (s.close.iloc[end]/s.open.iloc[start]-1)*100
def money(x): return f"{x:+,.2f}"
lines=[]
lines.append('# LAST TRADER STANDING — Báo cáo tuyển dụng')
lines.append('')
lines.append(f"- RUN_ID: `LTS-20261225`")
lines.append(f"- Chế độ: sáu agent trader riêng cho vòng loại; hai ghế sống sót chạy holdout; kiểm toán độc lập từng ghế")
lines.append(f"- Dữ liệu: Yahoo Finance chart API, lấy lúc {info['retrieved_at_utc']}; 1.200 phiên {info['first_date']} → {info['last_date']}; rổ SPY, QQQ, IWM, DIA, EFA, TLT, GLD, XLE; OHLC điều chỉnh chia tách, không tái đầu tư cổ tức")
lines.append(f"- Làm nóng: {info['windows']['warmup_sessions_1_200'][0]} → {info['windows']['warmup_sessions_1_200'][1]}")
lines.append(f"- Vòng loại: {info['windows']['qualification_sessions_201_900'][0]} → {info['windows']['qualification_sessions_201_900'][1]} (700 phiên)")
lines.append(f"- Holdout: {info['windows']['holdout_sessions_901_1200'][0]} → {info['windows']['holdout_sessions_901_1200'][1]} (300 phiên)")
lines.append('- Giả định: vốn giả lập 100.000 USD/ghế/vòng, mỗi lệnh tối đa 20% tiền mặt, long only, giữ tối đa 5 phiên, dừng lỗ cố định -4%, phí gốc 5bp/chiều, kịch bản căng thẳng 15bp/chiều')
lines.append('- Trạng thái: `READY` — đã chạy xong, không giao dịch thật')
lines.append('')
lines.append('## 01. Bảng xếp hạng gốc — vòng loại')
lines.append('')
lines.append('| Ghế | Chiến lược | Lệnh | Lãi gốc (USD) | Lệnh thắng lớn nhất | Lãi bỏ lệnh đó | Lãi phí 15bp | Max DD gốc | Kết quả |')
lines.append('|---|---|---:|---:|---:|---:|---:|---:|---|')
for seat in sorted(q, key=lambda s:-q[s]['baseline']['net_profit']):
    v=q[seat]; b=v['baseline']; st=v['stress']
    lines.append(f"| {seat} | {v['name']} | {b['trades']} | {money(b['net_profit'])} | {money(b['largest_winner_net'])} | {money(b['profit_without_largest'])} | {money(st['net_profit'])} | {b['max_drawdown_pct']:.2f}% | {'BỊ LOẠI' if v['eliminated'] else 'SỐNG SÓT'} |")
lines.append('')
lines.append(f"Tham chiếu: SPY mua tại mở cửa đầu vòng loại, bán tại đóng cửa cuối vòng loại: {spy_ret(200,899):+.2f}% (không trừ phí, không cùng mức phơi nhiễm vốn).")
lines.append('')
lines.append('## 02. Ai bị loại')
lines.append('')
for seat in ['T1','T2','T3','T4','T5','T6']:
    v=q[seat]
    lines.append(f"- **{seat} {v['name']}**: " + ('; '.join(v['reasons']) if v['reasons'] else 'qua mọi cổng vòng loại'))
lines.append('')
lines.append('Người dẫn đầu vòng loại là T5 Mean Reversion và T5 sống sót. Bốn ghế có lãi gốc vẫn bị loại, chủ yếu vì lỗ khi chi phí tăng gấp ba.')
lines.append('')
lines.append('## 03. Vòng chung kết — holdout')
lines.append('')
lines.append('| Ghế | Chiến lược | Lệnh | Lãi gốc (USD) | Lệnh thắng lớn nhất | Lãi bỏ lệnh đó | Lãi phí 15bp | Max DD gốc | Kết quả |')
lines.append('|---|---|---:|---:|---:|---:|---:|---:|---|')
for seat in ['T5','T2']:
    v=h[seat]; b=v['baseline']; st=v['stress']
    lines.append(f"| {seat} | {v['name']} | {b['trades']} | {money(b['net_profit'])} | {money(b['largest_winner_net'])} | {money(b['profit_without_largest'])} | {money(st['net_profit'])} | {b['max_drawdown_pct']:.2f}% | {'BỊ LOẠI' if v['eliminated'] else 'SỐNG SÓT'} |")
for seat in ['T1','T3','T4','T6']:
    lines.append(f"| {seat} | {q[seat]['name']} | — | — | — | — | — | — | NOT TESTED |")
lines.append('')
lines.append(f"Tham chiếu: SPY mua tại mở cửa đầu holdout, bán tại đóng cửa cuối holdout: {spy_ret(900,1199):+.2f}% (không trừ phí, phơi nhiễm vốn cao hơn nhiều so với các ghế).")
lines.append('')
lines.append('T2 Breakout bị loại ở holdout: lỗ gốc, lỗ sau khi bỏ lệnh thắng lớn nhất và lỗ ở kịch bản phí cao.')
lines.append('')
lines.append('## 04. Quyết định tuyển')
lines.append('')
lines.append('**Tuyển T5 — Mean Reversion làm ghế thắng nghiên cứu.**')
lines.append('')
t5q=q['T5']['baseline']; t5h=h['T5']['baseline']
lines.append(f"- Vòng loại: {money(t5q['net_profit'])} USD ({t5q['return_pct']:+.2f}% trên vốn), {t5q['trades']} lệnh, max drawdown {t5q['max_drawdown_pct']:.2f}%.")
lines.append(f"- Holdout: {money(t5h['net_profit'])} USD ({t5h['return_pct']:+.2f}% trên vốn), {t5h['trades']} lệnh, max drawdown {t5h['max_drawdown_pct']:.2f}%.")
lines.append(f"- Bỏ lệnh thắng lớn nhất vẫn dương ở cả hai vòng: vòng loại {money(t5q['profit_without_largest'])} USD, holdout {money(t5h['profit_without_largest'])} USD.")
lines.append(f"- Phí gấp ba vẫn dương ở cả hai vòng: vòng loại {money(q['T5']['stress']['net_profit'])} USD, holdout {money(h['T5']['stress']['net_profit'])} USD.")
lines.append('')
lines.append('### Vì sao chưa nên tin quá mức')
lines.append('')
share=t5h['largest_winner_net']/t5h['net_profit']*100
lines.append(f"- Lệnh thắng lớn nhất ở holdout chiếm {share:.1f}% tổng lãi holdout của T5; qua cổng loại nhưng mức phụ thuộc vẫn cao.")
lines.append('- Mỗi vòng T5 chỉ có 29 lệnh và phần lớn thời gian giữ tiền mặt; mẫu nhỏ, một chế độ thị trường khác có thể đảo kết quả.')
lines.append('- Mỗi lệnh chỉ dùng tối đa 20% tiền mặt nên cả lãi và drawdown đều bị nén; không so trực tiếp với mua-giữ 100% vốn.')
lines.append('- Giá không gồm cổ tức tái đầu tư, rổ ETF cố định ở hiện tại có thiên lệch sống sót, và khớp dừng lỗ là mô hình chứ không bảo đảm giá khớp thật.')
lines.append('- Sáu agent là các subagent riêng nhưng dùng chung hệ thống file/ngữ cảnh điều phối; tính độc lập là thủ tục, được bù bằng việc giám khảo tính lại 100% tín hiệu và khớp từng dòng.')
lines.append('- Đây là nghiên cứu giả lập, không phải khuyến nghị đầu tư; ghế thắng không được cấp quyền dùng tiền thật.')
lines.append('')
lines.append('## 05. Hồ sơ kiểm toán')
lines.append('')
lines.append('- Tín hiệu vòng loại: 6 file × 700 dòng, giám khảo tính lại độc lập, khớp 700/700 mỗi ghế, 0 dòng lệch.')
lines.append('- Tín hiệu holdout: T2 và T5, mỗi file 300 dòng, khớp 300/300 mỗi ghế, 0 dòng lệch.')
lines.append('- Kiểm toán từng ghế vòng loại: tín hiệu đầu tiên và giao dịch đầu tiên đều AGREE (chênh tối đa 1 cent do làm tròn phí).')
lines.append('- Kiểm toán holdout T2/T5: tín hiệu và giao dịch đầu tiên đều đúng; kiểm toán bắt được lệch làm tròn 1 cent trong sổ T2, engine đã sửa để tính lãi ròng từ phí chưa làm tròn và chạy lại toàn bộ, kết quả chính không đổi.')
lines.append('- Dữ liệu: 9.600 dòng giá, đủ 8 mã × 1.200 phiên, không trùng/thiếu, OHLC hợp lệ.')
lines.append('- Sổ giao dịch, đường vốn, file tín hiệu, xác nhận ghế và biên bản kiểm toán nằm trong thư mục chạy `run-20261225`.')
out='\n'.join(lines)+'\n'
(B/'REPORT.md').write_text(out)
Path.home().joinpath('workspace/your_files/last-trader-standing-report.md').write_text(out)
print(out)
