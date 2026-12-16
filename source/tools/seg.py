import sys,re
sys.path.insert(0,'/home/claude/hk/tools')
from bs4 import BeautifulSoup,NavigableString,Comment
from gloss import conv
INL={'a','b','strong','em','i','span','br','code','sup','sub','small','u','mark','img','svg','path','wbr','abbr','time','label','use','circle','rect','line','polyline','g','polygon'}
HAN=re.compile(r'[一-鿿]')
def blocks(root):
    out=[]
    def own(el):
        return any(isinstance(c,NavigableString) and not isinstance(c,Comment) and c.strip() for c in el.children)
    def walk(el):
        if el.name in('script','style','noscript','svg','template'): return
        kids=[c for c in el.children if getattr(c,'name',None)]
        if HAN.search(el.get_text()) is None and not (own(el)): 
            return
        blockkids=[k for k in kids if k.name not in INL]
        deep=any(d.name not in INL for k in kids for d in k.find_all(True)) if not blockkids else True
        if not blockkids and not deep and (own(el) or el.name in('p','h1','h2','h3','h4','h5','li','td','th','a','span','button','summary','strong','b')):
            if HAN.search(el.get_text()): out.append(el)
            return
        if own(el):
            for c in list(el.children):
                if isinstance(c,NavigableString) and not isinstance(c,Comment) and HAN.search(c): 
                    out.append(c)
        for k in kids: walk(k)
    walk(root); return out
def inner(b):
    return str(b) if isinstance(b,NavigableString) else b.decode_contents()
def load(p):
    h=open(f'/home/claude/hk/src/{p}.html').read()
    return BeautifulSoup(re.sub(r'</?wbr\s*/?>','',h),'lxml')
if __name__=='__main__':
    seen=set()
    for p in sys.argv[1:]:
        s=load(p); print('=====',p,'|',conv(s.title.get_text()),'|',conv((s.find('meta',{'name':'description'}) or {}).get('content','')))
        m=s.main
        for i,b in enumerate(blocks(m)):
            t=inner(b); t=re.sub(r'\s+',' ',t); t=re.sub(r'\s(class|style|target|rel|id|data-[\w-]+|aria-[\w-]+)="[^"]*"','',t); t=re.sub(r'<(svg).*?</\1>','<svg/>',t)
            t=t.replace('https://www.securevectors.com/zh-hant','~').replace('/zh-hant','~')
            k=re.sub(r'<[^>]+>','',t)
            if k in seen and len(k)<60: continue
            seen.add(k)
            print(i,(b.name if b.name else '#')+'|',conv(t))
