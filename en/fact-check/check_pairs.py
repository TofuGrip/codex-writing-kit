"""Check a list of draft claims against the same dated snapshot, without editing any file."""
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
import csv
import sys
root=Path(__file__).resolve().parent
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
rows=read(root.parent/'x-article-lab-en'/'references'/'articles.csv')
bylink={r['url']:r for r in rows}
if len(bylink)!=len(rows):raise ValueError('Duplicate URLs in the source table.')
claims=read(root/'claims.csv')
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow(['id','url','author','claimed_views','recorded_views','claimed_bookmarks','recorded_bookmarks','bookmarks_per_1k','result'])
def num(s):return int(s.strip().replace(',','').replace('，',''))
for claim in claims:
    key=claim['url'].strip()
    r=bylink.get(key)
    if r is None:
        out.writerow([claim['id'],key,'',claim['views'],'',claim['bookmarks'],'','','URL missing'])
        continue
    errors=[]
    for col in ('views','bookmarks'):
        try:
            if num(claim[col])!=num(r[col]):errors.append(col+' mismatch')
        except ValueError:errors.append(col+' must be an exact integer')
    rate=(Decimal(r['bookmarks'])*1000/Decimal(r['views'])).quantize(Decimal('.01'),rounding=ROUND_HALF_UP) if int(r['views']) else ''
    out.writerow([claim['id'],key,r['author'],claim['views'],r['views'],claim['bookmarks'],r['bookmarks'],rate,' / '.join(errors) or 'match'])
