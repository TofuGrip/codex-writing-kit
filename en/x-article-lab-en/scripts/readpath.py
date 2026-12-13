"""Read a Markdown draft without changing it. Line locations and lengths are for navigation, not scores."""
import re, sys
from pathlib import Path

def clean(s):
    s=re.sub(r'^# .*?\n','',s)
    s=re.sub(r'(?m)^#+ |^> |^- ','',s)
    s=re.sub(r'!\[[^\]]*\]\([^)\n]+\)','',s)
    s=re.sub(r'\[([^\]]+)\]\(https?://[^)\n]+\)',r'\1',s)
    return s.replace('*','').replace('```','').strip()

def size(s):
    return len(re.sub(r'\s+', '', clean(s)))

def main(path, needles):
    raw=Path(path).read_text(encoding='utf-8-sig')
    lines=raw.splitlines(keepends=True)
    plain=clean(raw)
    n=size(raw)
    print('Non-space characters',n,'Han characters',len(re.findall('[㐀-䶿一-鿿]',plain)))
    fenced=False
    marks=[]
    blocks=images=0
    for i,line in enumerate(lines):
        if line.lstrip().startswith('```'):
            fenced=not fenced
            blocks+=int(fenced)
            continue
        if fenced: continue
        images+=len(re.findall(r'!\[[^\]]*\]\(',line))
        if re.match('^## ',line) or any(k in line for k in needles):
            marks.append(i)
    print('Fenced blocks',blocks,'Inline images',images,'Unclosed fence',fenced)
    for i in marks:
        offset=size(''.join(lines[:i]))
        print(f'L{i+1}\t{offset}\t{offset/max(1,n):.1%}\t{lines[i].strip()[:55]}')
if __name__=='__main__':
    if len(sys.argv)<2: raise SystemExit('python3 readpath.py <draft.md> [text ...]')
    main(sys.argv[1],sys.argv[2:])
