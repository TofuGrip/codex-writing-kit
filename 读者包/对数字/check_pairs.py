"""Check a list of draft claims against the same dated snapshot, without editing any file."""
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
import csv
import sys
root=Path(__file__).resolve().parent
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
rows=read(root.parent/'x-article-lab'/'references'/'articles.csv')
bylink={r['原帖']:r for r in rows}
if len(bylink)!=len(rows):raise ValueError('请先核对表中重复的原帖链接。')
claims=read(root/'待核对的数字.csv')
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow(['编号','原帖','作者','稿件曝光','表中曝光','稿件收藏','表中收藏','表中千次曝光收藏','核查结果'])
def num(s):return int(s.strip().replace(',','').replace('，',''))
for claim in claims:
    key=claim['原帖'].strip()
    r=bylink.get(key)
    if r is None:
        out.writerow([claim['编号'],key,'',claim['曝光'],'',claim['收藏'],'','','没有匹配链接，待查'])
        continue
    errors=[]
    for col in ('曝光','收藏'):
        try:
            if num(claim[col])!=num(r[col]):errors.append(col+'不一致')
        except ValueError:errors.append(col+'需要未取整的整数')
    rate=(Decimal(r['收藏'])*1000/Decimal(r['曝光'])).quantize(Decimal('.01'),rounding=ROUND_HALF_UP) if int(r['曝光']) else ''
    out.writerow([claim['编号'],key,r['作者'],claim['曝光'],r['曝光'],claim['收藏'],r['收藏'],rate,'、'.join(errors) or '两项相符'])
