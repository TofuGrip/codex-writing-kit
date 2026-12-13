"""Offline filter for the 2026-12-13 article snapshot. No network or external dependencies."""
import argparse,csv,sys
from pathlib import Path

def select(rows, lang='en',topic='',query='',limit=20000,all_accounts=False,order='bookmarks',unique=False):
    result=[]
    for r in rows:
        if lang!='all' and r['language']!=lang:continue
        if topic and topic.casefold() not in r['topic'].casefold():continue
        if query and query.casefold() not in r['title'].casefold():continue
        v,b,f=[int(r[s]) for s in ['views','bookmarks','followers']]
        if not all_accounts and not(1<=f<=limit and v>=100000 and v>=10*f and b>=500):continue
        if order=='bookmarks_per_1k' and not v:continue
        if order=='views_per_follower' and not f:continue
        result.append(r)
    def key(r):
        v,b,f=[int(r[s]) for s in ['views','bookmarks','followers']]
        value=b*1000/v if order=='bookmarks_per_1k' else v/f if order=='views_per_follower' else int(r[order])
        return (-value,-b,-v,r['url'])
    result.sort(key=key)
    if unique:
        d={}
        for r in result:d.setdefault(r['author'].lower(),r)
        result=list(d.values())
    return result

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--lang',choices=['zh','en','all'],default='en')
    ap.add_argument('--topic',default='')
    ap.add_argument('--query',default='')
    ap.add_argument('--max-fans',type=int,default=20000)
    ap.add_argument('--all-accounts',action='store_true')
    ap.add_argument('--order',choices=['bookmarks','views','likes','quotes','bookmarks_per_1k','views_per_follower'],default='bookmarks')
    ap.add_argument('--unique',action='store_true')
    ap.add_argument('--top',type=int,default=10)
    a=ap.parse_args()
    src=Path(__file__).resolve().parent.parent/'references'/'articles.csv'
    with src.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
    data=select(rows,a.lang,a.topic,a.query,a.max_fans,a.all_accounts,a.order,a.unique)
    print('Rows',len(data),'authors',len(set(r['author'].lower() for r in data)),'sorted by',a.order,'filter','all accounts' if a.all_accounts else 'smaller accounts')
    writer=csv.DictWriter(sys.stdout,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
    writer.writeheader()
    writer.writerows(data[:max(0,a.top)])
if __name__=='__main__':main()
