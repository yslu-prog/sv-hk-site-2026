import re,glob,os,sys
from bs4 import BeautifulSoup
R='/home/claude/hk/site/'
FL=re.compile('台灣|臺灣|金管會|數發部|新台幣|TWD|NT\\$|個資|資安(?!全)|軟體|硬體|網路|弱點|特約商店|廠商|業者|稽核|品質|螢幕|簡訊|專案|流程圖表|支援度|大陸|外包|遷移|刷卡|主管機關|LINE|認證懶|GDPR|CRA|醫療|日本|網紅|機構機構|[一-鿿]{2,4}(?P<x>[一-鿿]{2})(?P=x)')
n=0;bad=0
for f in sorted(glob.glob(R+'**/index.html',recursive=True)):
    s=BeautifulSoup(open(f).read(),'lxml'); p=f[len(R):-11]
    for a in s.find_all('a',href=True):
        h=a['href']
        if re.match('https?:|mailto:|tel:|javascript',h): 
            if 'zh-hant' in h and a.get('hreflang')!='zh-TW': print('EXT',p,h)
            continue
        q,_,fr=h.partition('#'); t=os.path.normpath(os.path.join(os.path.dirname(f),q)) if q else os.path.dirname(f)
        if not os.path.exists(t+'/index.html'): print('DEAD',p,h); bad+=1
        elif fr and not re.match('contact|quote|signup',fr):
            tt=s if not q else BeautifulSoup(open(t+'/index.html').read(),'lxml')
            if not tt.find(id=fr): print('ANCHOR',p,h); bad+=1
    if '⟦' in s.get_text() or '~/' in str(s): print('TILDE',p, re.findall('.{20}~/.{20}',str(s))[:3])
    if len(sys.argv)>1:
        seen=set()
        for x in s.find_all(string=FL):
            if x.parent.name in('script','style'): continue
            m=FL.search(x); w=m[0]; c=x.strip()[max(0,m.start()-18):m.end()+18]
            if c not in seen: seen.add(c); print(p[:34],'|',w,'|',c)
print('bad',bad)
