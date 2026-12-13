"""Offline filter for the 2026-12-13 article snapshot. No network or external dependencies."""
import argparse,csv,sys
from pathlib import Path

def select(rows, lang='中',topic='',query='',limit=20000,all_accounts=False,order='收藏',unique=False):
    result=[]
    for r in rows:
        if lang!='全部' and r['语种']!=lang:continue
        if topic and topic not in r['主题']:continue
        if query and query.casefold() not in r['原标题'].casefold():continue
        v,b,f=[int(r[s]) for s in ['曝光','收藏','粉丝快照']]
        if not all_accounts and not(1<=f<=limit and v>=100000 and v>=10*f and b>=500):continue
        if order=='千次曝光收藏' and not v:continue
        if order=='曝光倍数' and not f:continue
        result.append(r)
    def key(r):
        v,b,f=[int(r[s]) for s in ['曝光','收藏','粉丝快照']]
        value=b*1000/v if order=='千次曝光收藏' else v/f if order=='曝光倍数' else int(r[order])
        return (-value,-b,-v,r['原帖'])
    result.sort(key=key)
    if unique:
        d={}
        for r in result:d.setdefault(r['作者'].lower(),r)
        result=list(d.values())
    return result

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--lang',choices=['中','英','全部'],default='中')
    ap.add_argument('--topic',default='')
    ap.add_argument('--query',default='')
    ap.add_argument('--max-fans',type=int,default=20000)
    ap.add_argument('--all-accounts',action='store_true')
    ap.add_argument('--order',choices=['收藏','曝光','点赞','引用','千次曝光收藏','曝光倍数'],default='收藏')
    ap.add_argument('--unique',action='store_true')
    ap.add_argument('--top',type=int,default=10)
    a=ap.parse_args()
    src=Path(__file__).resolve().parent.parent/'references'/'articles.csv'
    with src.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
    data=select(rows,a.lang,a.topic,a.query,a.max_fans,a.all_accounts,a.order,a.unique)
    print('样本',len(data),'作者',len(set(r['作者'].lower() for r in data)),'排序',a.order,'筛选','不限账号' if a.all_accounts else '小账号')
    writer=csv.DictWriter(sys.stdout,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
    writer.writeheader()
    writer.writerows(data[:max(0,a.top)])
if __name__=='__main__':main()
