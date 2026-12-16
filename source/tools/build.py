import sys,re,os,json,shutil,html as H
R='/home/claude/hk'; sys.path[:0]=[R+'/tools',R+'/ov']
from seg import load,blocks,HAN
from gloss import conv as conv0
from bs4 import BeautifulSoup,NavigableString,Comment
import static2,card,art_full,art_part
TW='https://www.securevectors.com/zh-hant'; OUT=R+'/site'
G2=[(r'組態',r'配置'),(r'落地執行',r'落實'),(r'網絡市集',r'網上市集'),(r'稽認',r'審核'),(r'漏洞與漏洞',r'漏洞'),(r'審核與審核',r'審核'),(r'付款付款',r'付款'),(r'支付支付',r'支付'),(r'電商營辦商',r'網店營辦商'),(r'電商網站',r'網店'),(r'帳密',r'帳戶密碼'),(r'刷卡',r'信用卡付款'),(r'情資',r'情報'),(r'營收',r'營業額'),(r'高階',r'高級'),(r'上架',r'上線'),
(r'一支腳本',r'一段腳本'),(r'科普丨',r''),(r'網絡網絡',r'網絡'),(r'懶人包】',r'懶人包】'),(r'推播',r'推送'),(r'螢幕',r'屏幕'),(r'您的辦公辦事處|辦公辦事處',r'辦事處'),(r'網絡安全主管',r'網絡安全負責人'),(r'值班主管',r'值班主任'),(r'公營機構招標項目供應商',r'政府招標項目供應商'),(r'認證懶人包',r'合規懶人包'),(r'逕行',r'直接'),(r'機櫃',r'機櫃'),(r'時程',r'時間表'),(r'視覺化',r'圖像化'),(r'瞭解',r'了解'),(r'因應方向',r'應對方向'),(r'因應',r'應對'),(r'總時間表表',r'總時間表'),(r'時間表表',r'時間表'),(r'專線',r'專線'),(r'端末',r'終端'),(r'短訊',r'短訊'),(r'卡壓機|壓印機',r'壓卡機'),(r'獨立性要求',r'獨立性要求'),(r'數入卡號',r'輸入卡號'),(r'行動裝置',r'流動裝置'),(r'(\S)丨',r'\1｜'),(r'流動應用程式 的',r'流動應用程式的'),(r'網域',r'域名'),(r'取得認證',r'取得認證'),(r'懲處',r'處分'),(r'營業額服務',r'核心營運服務'),(r'可列入審核的選項',r'可以考慮的選項'),(r'納入審核選項',r'納入考慮'),(r'正在審核 FIM',r'正在評估 FIM'),(r'審核是否採用',r'評估是否採用'),(r'儘早',r'盡早'),(r'透過第二管道|第二管道',r'第二渠道'),(r'訂位',r'訂座'),(r'審檢視查項目',r'審核查驗項目'),(r'主帳戶',r'主帳號'),(r'商戶（商戶）',r'商戶'),(r'（Merchant，文內簡稱商戶）',r'（Merchant）'),(r'信用卡付款卡片',r'信用卡'),(r'盜用信用卡卡片',r'被盜用的信用卡'),(r'後 4 碼',r'尾 4 位'),(r'後四碼',r'尾四位'),(r'前 (\d) 碼',r'首 \1 位'),(r'(\d) 碼',r'\1 位'),(r'詐欺',r'欺詐'),(r'店家',r'商戶'),(r'新創團隊',r'初創團隊'),(r'營運持續',r'業務持續運作'),(r'讀卡機',r'讀卡器'),(r'貴公司',r'貴機構'),(r'告警',r'警示'),(r'終端機',r'終端'),(r'在地資源',r'本地資源'),(r'與在地',r'與本地'),(r'除錯',r'偵錯'),(r'多因子',r'多因素'),(r'目標式風險分析',r'目標風險分析'),(r'監理',r'監管'),(r'外包',r'外判'),(r'量子安全遷移',r'量子安全過渡'),(r'遷移',r'過渡'),(r'汰換',r'更換'),(r'準備度',r'準備度')]
MON={m:i+1 for i,m in enumerate('一月 二月 三月 四月 五月 六月 七月 八月 九月 十月 十一月 十二月'.split())}
def conv(t):
    t=conv0(t)
    for a,b in G2: t=re.sub(a,b,t)
    return re.sub(r'(十一月|十二月|[一二三四五六七八九十]月) (\d{1,2}), (\d{4})',lambda m:f'{m[3]} 年 {MON[m[1]]} 月 {m[2]} 日',t)
zd=lambda d:'{} 年 {} 月 {} 日'.format(*map(int,d.split('-')))
# ---------- 頁面清單 ----------
STAT=['index','pci-dss','pci-dss-compliance-for-dummies','pci-dss-consulting','pci-asv-buy-online','pci-3ds','pci-pin-security','saq-diy','secucompliance','technical-inspection','card-terminal-testing','informationsecurity','personaldata','about-us','contact-us','knowledge-center','privacy-policy']
ORDER=['hkma-pqc-quantum-preparedness','hong-kong-merchant-pci-dss-levels','pci-dss-card-data-non-retention','supply-chain-attack-vendor-management','pci-dss-risk-entry-points-defense','what-is-your-saq-type','pci-approved-scanning-vendor-asv','iso-27701-hong-kong-privacy','what-is-pqc-post-quantum-cryptography','pqc-standards-ml-kem-ml-dsa-migration','pci-3ds-assessment-and-certification','pci-dss-v4-0-12-4-2-2','isms-ai-accelerated-attacks','pci-dss-12-requirements-explained','pci-dss-6-4-3-11-6-1-payment-page-scripts','tls-version-compliance-pci-dss-strong-cryptography','fim-file-integrity-monitoring-pci-dss-11-5-2','pci-dss-vulnerability-scan-vs-penetration-test','credit-card-bin-compliance-guide-pci-dss-rules-for-8-digit-bin-storage-and-display','a-guide-to-understanding-internal-auditors-for-system-certification','why-your-asv-scan-keeps-failing-cvss-thresholds-false-positives-what-to-fix']
TOPIC={'hkma':'PQC','what-is-pqc':'PQC','pqc-':'PQC','iso-':'ISO','isms':'ISO','a-guide':'ISO','pci-approved':'ASV','why-your-asv':'ASV','pci-dss-vuln':'ASV'}
topic=lambda s:next((v for k,v in TOPIC.items() if s.startswith(k)),'PCI DSS')
A={}
for s in ORDER:
    if s in art_full.FULL: a=dict(art_full.FULL[s]); a['full']=1
    else: a=dict(art_part.PART[s]); a['base']='news__'+s
    b=load(a['base']); hero=b.main
    a.setdefault('desc',conv((b.find('meta',{'name':'description'}) or {}).get('content','')))
    if 'date' not in a:
        m=re.search(r'(\d{4}) 年 (\d+) 月 (\d+) 日',b.select_one('.sva-date').get_text()); a['date']='%s-%02d-%02d'%(m[1],int(m[2]),int(m[3]))
    a.setdefault('cat','知識'); im=b.select_one('.sv-article-cover'); a['img']=im['src'] if im else b.find('meta',{'property':'og:image'})['content']
    if s.startswith('hkma'): a['img']='https://cdn.prod.website-files.com/6a584d9666c0b548007a776f/6a5de36539bcb9fdcd9de134_sv-card-shield.png'
    a['topic']=topic(s); A[s]=a
PAGES=set(STAT)|{'news/'+s for s in ORDER}
OLD={'news/pqc-migration-fsc-guideline-2026':'news/hkma-pqc-quantum-preparedness','news/who-need-pci-dss-compliance':'news/hong-kong-merchant-pci-dss-levels','news/pci-dss-compliance-process':'news/hong-kong-merchant-pci-dss-levels','news/who-protects-your-personal-privacy-understanding-the-iso-27701-privacy-information-management-system':'news/iso-27701-hong-kong-privacy','pci-3ds-consulting':'pci-3ds','gdpr-consulting':'personaldata','outsourcing-audits':'secucompliance','secucollab':'secucompliance','medical-device-cybersecurity':'card-terminal-testing','cra-ict-deep-dive':'card-terminal-testing'}
LOG=[]
EXT={'events','testimonials','pci-dss-training-course'}  # 香港版沒有的頁，連去台灣版
MENUDROP={'pci-3ds-consulting','gdpr-consulting','outsourcing-audits','secucollab','medical-device-cybersecurity'}
def rel(target,page):
    depth=0 if page=='index' else page.count('/')+1
    p,_,h=target.partition('#'); p=p.strip('/')
    base='../'*depth or './'
    return (base+(p+'/' if p and p!='index' else ''))+('#'+h if h else '')
def fixlinks(root,page,keep_unknown=False):
    for a in list(root.find_all('a',href=True)):
        h=a['href']
        if h.startswith('~'): h=TW+h[1:]
        if h.startswith('/zh-hant'): h='https://www.securevectors.com'+h
        if not h.startswith(TW): continue
        t=h[len(TW):].lstrip('/'); p,_,fr=t.partition('#'); p=p.strip('/') or 'index'
        p=OLD.get(p,p)
        if p==page or (page in('card-terminal-testing',) and p=='technical-inspection' and fr): 
            a['href']='#'+fr if fr else rel(p,page)
            if not fr and page=='index': a['href']='./'
            continue
        if p in EXT: a['href']=TW+'/'+p; a['target']='_blank'; a['rel']='noopener'; continue
        if p in PAGES: a['href']=rel(p+('#'+fr if fr else ''),page); continue
        LOG.append((page,p,a.get_text()[:30])); a['data-dead']='1'
KEEPJS={'0e9e3a','5667fe','b7bce1','5b04ea','533582','ee3a6f','1074e5','fb2faf','e83d74','6b197f'}
import hashlib
COMMON=open(R+'/tools/common.js').read()
def scripts(s,page):
    for x in s.find_all('script'):
        t=x.string or ''
        if x.get('src') or x.get('type')=='application/ld+json' or hashlib.md5(t.encode()).hexdigest()[:6] not in KEEPJS: x.decompose(); continue
        t=re.sub(r"'/zh-hant/(saq-diy|news/what-is-your-saq-type)'",lambda m:"'"+rel(m[1],page)+"'",t)
        t=t.replace('location.pathname',"'/zh-hant/%s'"%page).replace('document.documentElement.lang',"'zh-TW'")
        if HAN.search(t): t=conv(t).replace('我適用哪一種 SAQ？','我適用哪一種 SAQ？').replace('手機信用卡付款','手機收款')
        x.string=t
def setinner(el,h):
    if isinstance(el,NavigableString): el.replace_with(NavigableString(h)); return
    f=BeautifulSoup('<x>'+h+'</x>','html.parser').x
    # 保留原元素內 span/a 的 class 與 target
    olds={}
    for o in el.find_all(True): olds.setdefault(o.name,[]).append(dict(o.attrs))
    for n in f.find_all(True):
        l=olds.get(n.name)
        if l:
            at=l.pop(0) if len(l)>1 else l[0]
            for k,v in at.items():
                if k in('class','target','rel','style') : n.attrs.setdefault(k,v)
    svgs=[v.extract() for v in el.find_all('svg')]
    el.clear()
    for c in list(f.contents): el.append(c.extract())
def drop(el):
    if isinstance(el,NavigableString): el.extract(); return
    p=el.parent
    while p is not None and p.name in('li','div') and not p.get_text(strip=True).replace(el.get_text(strip=True),'',1) and not p.find('img'): el,p=p,p.parent
    el.decompose()
def faq(main):
    q=[]
    for p in main.find_all('p'):
        st=p.find('strong')
        if st and re.match(r'^Q\d*[：:]',st.get_text(strip=True)) and len(p.get_text())>len(st.get_text())+5:
            q.append((re.sub(r'^Q\d*[：:]\s*','',st.get_text(strip=True)),re.sub(r'^A[：:]\s*','',p.get_text().replace(st.get_text(),'',1).strip())))
    for d in main.find_all('details'):
        su=d.find('summary')
        if su and ('？' in su.get_text() or '嗎' in su.get_text()) and d.find('p'): q.append((re.sub(r'^Q[：:]\s*','',su.get_text(strip=True)),re.sub(r'\s+',' ',d.get_text(' ',strip=True).replace(su.get_text(' ',strip=True),'',1)).strip()))
    return q
URL='https://www.securevectors.com/zh-hk/'
def ld(s,page,title,desc,main,art=None):
    u=URL+('' if page=='index' else page); org={'@type':'Organization','@id':URL+'#organization','name':'安律國際 Secure Vectors','url':URL}
    g=[{'@type':'WebPage','@id':u,'url':u,'name':title,'description':desc,'inLanguage':'zh-HK'},org]
    if art: g.append({'@type':'Article','headline':art['title'],'description':desc,'datePublished':art['date'],'dateModified':'2026-12-16','image':art['img'],'inLanguage':'zh-HK','author':{'@id':URL+'#organization'},'publisher':{'@id':URL+'#organization'},'mainEntityOfPage':u})
    q=faq(main)
    if q: g.append({'@type':'FAQPage','mainEntity':[{'@type':'Question','name':a,'acceptedAnswer':{'@type':'Answer','text':b}} for a,b in q]})
    x=s.new_tag('script',type='application/ld+json'); x.string=json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False); s.head.append(x)
    return len(q)
def header_footer(s,page):
    hd=s.find('header',class_='sv-header')
    for a in hd.find_all('a',hreflang=True):
        k=a['hreflang']
        if k=='zh-TW': a.string='繁體中文（台灣）'; a['class']=[c for c in a.get('class',[]) if c!='w--current']; a.attrs.pop('aria-current',None); a['data-ext']='1'
    it=hd.find('a',hreflang='zh-TW')
    if it:
        li=it.find_parent(class_='w-locales-item'); n=BeautifulSoup(str(li),'html.parser').find(class_='w-locales-item'); na=n.a; na['hreflang']='zh-HK'; na['href']='~'; na.string='繁體中文（香港）'; na['class']=na.get('class',[])+['w--current']; na.attrs.pop('data-ext',None); li.insert_before(n)
        it['href']='https://www.securevectors.com/zh-hant?tw'
    for d in hd.select('.lang-switcher-label'): d.string='繁中（香港）'
    for a in hd.find_all('a',href=re.compile('securevectorlab.com')): a['href']='~/card-terminal-testing'
    bl=blocks(hd)
    T={'網絡安全實驗室 ▾':'信用卡機檢測 ▾','網絡安全實驗室':'信用卡機檢測'}
    for b in bl:
        if not b.name: continue
        t=conv(b.get_text())
        if t in T:
            for n in b.find_all(string=re.compile('實驗室')): n.replace_with(NavigableString('信用卡機檢測'))
            for n in b.find_all(string=re.compile('^\\s*資安$')): n.extract()
        elif t.startswith('安律網絡安全實驗室'): setinner(b,re.sub(r'安律網絡安全實驗室',r'信用卡機檢測',re.sub(r'ISO 17025 認可實驗室','EMV L1–L3、PCI PTS 與 MPoC',conv(b.decode_contents()))))
        elif b.name=='a' and t.startswith('資訊安全'): setinner(b,conv(b.decode_contents()).replace('資訊安全','ISO 27001',1).replace('ISO 27001 / 20000 / 22301','資訊安全管理輔導'))
        elif b.name=='a' and t.startswith('個人資料相關'): setinner(b,conv(b.decode_contents()).replace('個人資料相關','ISO 27701').replace('私隱保護與檢查','私隱管理與《私隱條例》'))
        elif '活動' in t and t.startswith('消息與活動'): [n.replace_with(NavigableString(conv(n).replace('消息與活動','文章與活動'))) for n in b.find_all(string=re.compile('消息與活動'))]
        elif b.name=='a' and t.startswith('最新消息'): setinner(b,conv(b.decode_contents()).replace('最新消息','所有文章').replace('行業動態與 PCI 知識','PCI DSS、PQC 與 ISO 27001'))
        elif b.name=='a' and t in('國際資訊安全標準顧問服務','管理制度','個人資料私隱保護標章輔導顧問','個人資料保護適法性檢視作業'): b['data-dead']='1'
    ft=s.find('footer',class_='sv-footer')
    for b in blocks(ft):
        if not b.name: continue
        t=conv(b.get_text())
        if t=='台北 · 台灣': b.string='香港 · 九龍觀塘'
        elif t.startswith('PCI 3DS')and b.name=='option': pass
        elif '客戶推薦' in t: b.string='客戶感言'; b['href']='~/testimonials'
        elif t=='最新消息': b.string='所有文章'
    for a in ft.find_all('a',href=re.compile('^tel:')): a.decompose()
    for o in ft.find_all('option'):
        t=conv(o.get_text())
        if '實驗室' in t: o.string='信用卡機檢測'
    REL={'Related':'相關連結','Events':'活動','New to PCI DSS?':'PCI DSS 懶人包','Technical Services':'技術檢測'}
    for e in s.select('.sv-rel-h,.sv-rel-a'):
        if e.get_text(strip=True) in REL: e.string=REL[e.get_text(strip=True)]
    NAV={'顧問服務':'~/pci-dss-consulting','信用卡機檢測':'~/card-terminal-testing','合規管理方案':'~/secucompliance'}
    for a in hd.find_all('a',href=True):
        k=conv(a.get_text()).replace('▾','').strip()
        if k in NAV: a['href']=NAV[k]
    for root in(hd,ft):
        for a in root.find_all('a',href=True):
            if a['href'].startswith(TW) and a['href'][len(TW):].strip('/').split('#')[0] in MENUDROP: a['data-dead']='1'
    for n in hd.find_all(string=re.compile('PCI DSS Training Course|QSA-led')): n.replace_with(NavigableString(n.replace('PCI DSS Training Course','PCI DSS 培訓課程').replace('QSA-led','QSA 顧問親授')))
    fixlinks(hd,page); fixlinks(ft,page)
    for root in(hd,ft):
        for a in root.find_all(attrs={'data-dead':True}): a.decompose()
    for a in hd.find_all('a',hreflang='zh-TW'): a['href']='https://www.securevectors.com/zh-hant'
def finish(s,page,title,desc,art=None):
    hd=s.head; s.html['lang']='zh-HK'
    for st in s.find_all('style'):
        if st.string: st.string=st.string.replace('[lang^="zh-TW"]','[lang^="zh-HK"]')
    for e in s.find_all(['iframe','noscript']): e.decompose()
    for e in s.select('#hubspot-messages-iframe-container,[id^=hs-]'): e.decompose()
    for l in hd.find_all('link',hreflang=True): l.decompose()
    for l in hd.find_all('link',rel='canonical'): l.decompose()
    for l in s.find_all('link',href=re.compile('hsappstatic|hubspot')): l.decompose()
    for m in hd.find_all('meta'):
        n=m.get('name') or m.get('property') or ''
        if n=='google-site-verification' or n=='robots': m.decompose(); continue
        if n.endswith('description'): m['content']=desc
        if n in('og:title','twitter:title'): m['content']=title
        if art and n in('og:image','twitter:image'): m['content']=art['img']
    s.title.string=title
    for at in({'name':'robots','content':'noindex, nofollow'},): 
        m=s.new_tag('meta'); m['name']=at['name']; m['content']=at['content']; hd.insert(0,m)
    f=s.new_tag('link',rel='stylesheet',href='https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+HK:wght@400;500;700&family=Noto+Sans+TC:wght@400;500;700&display=swap'); hd.append(f)
    # 全站文字轉換
    for t in list(s.find_all(string=True)):
        if isinstance(t,Comment): t.extract(); continue
        if t.parent.name in('script','style'): continue
        if t.find_parent(attrs={'data-hk':True}): continue
        if HAN.search(t): t.replace_with(NavigableString(conv(str(t))))
    for e in s.find_all(True):
        for k in('alt','aria-label','title','placeholder','data-tag','data-t'):
            if e.get(k) and HAN.search(e[k]): e[k]=conv(e[k])
        if e.get('lang') in('zh-Hant','zh-TW'): e['lang']='zh-Hant-HK' if e.name!='html' else 'zh-HK'
    for f in s.find_all('form'): f['action']='#'; f['data-demo']='1'; f.attrs.pop('onsubmit',None); f.attrs.pop('method',None)
    for i in s.find_all('input',attrs={'name':re.compile('access_key')}): i.decompose()
    scripts(s,page); nq=ld(s,page,title,desc,s.main,art)
    x=s.new_tag('script'); x.string=COMMON; s.body.append(x)
    d=OUT if page=='index' else f'{OUT}/{page}'; os.makedirs(d,exist_ok=True)
    h=str(s); open(d+'/index.html','w').write('<!DOCTYPE html>\n'+re.sub(r'^<!DOCTYPE html>\s*','',h,flags=re.I)); return nq
def apply(s,ov,href={}):
    bl=blocks(s.main)
    for i in href: bl[i]['href']=href[i]
    for i,h in ov.items():
        el=bl[i]
        if h is None: drop(el); continue
        if not isinstance(el,NavigableString): el['data-hk']='1'
        setinner(el,h)
def degsap(s):
    for e in s.find_all(attrs={'aria-label':True}):
        if not e.select('.gsap_split_word'): continue
        for c in e.find_all(True):
            if c.select(':scope > .gsap_split_word'): c.string=re.sub(r'\s+','',c.get_text())
def card_html(s,page):
    a=A[s]; return f'<a class="sva-rel-card" href="~/news/{s}" data-hk="1"><img alt="" loading="lazy" src="{a["img"]}"/><span class="sva-rel-k">{a["cat"]} · {zd(a["date"])}</span><span class="sva-rel-t">{a["title"]}</span></a>'
def related(s):
    t=A[s]['topic']; same=[x for x in ORDER if x!=s and A[x]['topic']==t]; oth=[x for x in ORDER if x!=s and x not in same]
    i=ORDER.index(s); same.sort(key=lambda x:abs(ORDER.index(x)-i)); return (same+oth)[:3]
def rest(s,p):
    for c in s.body.find_all(recursive=False):
        if c.name and c.name not in('header','footer','main'): fixlinks(c,p)
    for e in s.find_all('section')+s.find_all('div',class_='mcta'):
        if not e.find_parent(['header','footer']): fixlinks(e,p)
def build():
    shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT); rep=[]
    for p in STAT:
        src='technical-inspection' if p=='card-terminal-testing' else p
        s=load(src)
        if p=='card-terminal-testing': meta,ov,hr=card.META,card.OV,card.HREF
        else: meta,ov,hr=static2.META[p],static2.OV.get(p,{}),HREFS.get(p,{})
        apply(s,ov,hr)
        if p=='about-us':
            degsap(s)
            for st in s.select('.stat'):
                if '市場' in st.get('aria-label',''): st['aria-label']='4 項 PCI SSC 認可資格'; st.select_one('.v').string='4'; st.select_one('.k').string='項 PCI SSC 認可資格'
        if p=='index':
            for e,v in zip(s.select('.sv2-hstat-num'),('300+','16','4')): e.string=v
            C=['hong-kong-merchant-pci-dss-levels','hkma-pqc-quantum-preparedness','pci-dss-card-data-non-retention']
            car=s.select_one('.sv2-news-carousel'); ims=car.select('img.sv2-slide-img'); ls=[a for a in car.find_all('a',href=True) if 'sv2-news-slide' in (a.get('class') or []) or '/news' in a['href']]
            for a in ls:
                txt=a.get_text()+(a.parent.get_text() if a.parent else '')
                k=next((c for c in C if A[c]['title'][:8] in (a.find_parent(class_=re.compile('slide')) or a).get_text()),None)
                if k: a['href']='~/news/'+k
            for im in ims:
                sl=im.find_parent(class_=re.compile('slide'));k=next((c for c in C if A[c]['title'][:8] in (sl.get_text() if sl else '')),None)
                if k: im['src']=A[k]['img']; im.attrs.pop('srcset',None); im['alt']=A[k]['title']
            for d in car.select('.sv2-dots,[class*=dots]')+s.select('.sv2-news-dots'): d.clear()
        if p=='pci-dss-compliance-for-dummies':
            for nv in s.main.select('.pd .nav[role=tablist]'): nv.clear()
            L=s.main.select_one('#local'); [x.decompose() for x in L.select('[role=tablist],#lc-tw')]
            k=L.select_one('#lc-hk'); k.attrs.pop('hidden',None); k.attrs={'class':k.get('class',[])}; [h.decompose() for h in k.find_all('h4')]
        if p=='card-terminal-testing':
            fq=BeautifulSoup('<section aria-labelledby="faq-h" class="block" id="faq"><div class="wrap"><h2 id="faq-h">常見問題</h2><p class="sec-intro">送檢前最常被問到的五件事。</p><div class="faq">'+''.join(f'<details data-hk="1"><summary>{q}</summary><div class="ans"><p>{x}</p></div></details>' for q,x in card.FAQ)+'</div></div></section>','html.parser')
            s.main.select_one('#why').insert_after(fq)
            for st in load('pci-asv-buy-online').find_all('style'):
                if '.faq' in (st.string or ''): s.head.append(BeautifulSoup('<style>'+'\n'.join(re.findall(r'[^{}]*\.faq[^{}]*\{[^{}]*\}',st.string))+'</style>','html.parser'))
        if p=='about-us':
            for n in s.find_all(string=re.compile('20000')): n.replace_with(NavigableString(n.replace('ISO 20000','ISO 27701')))
        if p=='informationsecurity':
            for n in s.main.find_all(string='20'): n.replace_with(NavigableString('27'))
            for n in s.find_all(string=re.compile('20000')): n.replace_with(NavigableString(n.replace('ISO/IEC 20000','ISO/IEC 27701').replace('ISO 27001 / 20000 / 22301','ISO 27001 輔導')))
            for n in s.main.find_all(string=re.compile('^\\s*資訊服務管理系統')): n.replace_with(NavigableString('私隱資訊管理系統'))
        if p=='knowledge-center': listing(s)
        fixlinks(s.main,p); [a.decompose() for a in s.main.find_all(attrs={'data-dead':True})]
        rest(s,p); [a.decompose() for a in s.body.find_all(attrs={'data-dead':True})]; header_footer(s,p); rep.append((p,finish(s,p,*meta)))
    for sl in ORDER:
        a=A[sl]; pg='news/'+sl; s=load(a['base']); m=s.main
        if a.get('full'):
            rt=m.select_one('.w-richtext'); n=BeautifulSoup('<div class="w-richtext" data-hk="1">'+a['body']+'</div>','html.parser').div
            old=m.select_one('.sva-main .w-richtext') or rt; old.replace_with(n)
        else: apply(s,a['ov'])
        for p in m.find_all('p'):
            if re.fullmatch(r'\s*(本文由.*審閱。)\s*',p.get_text()): p.decompose()
        e=m.select('.sv-eyebrow-part'); e[0].string=a['cat']; e[-1].string=zd(a['date'])
        for q,v in(('.sv-page-hero-title',a['title']),('.sv-page-hero-sub',a['desc']),('.sva-date',('更新日期：' if a['date']=='2026-12-16' else '')+zd(a['date']))):
            x=m.select_one(q); x.string=v; x['data-hk']='1'
        cv=m.select_one('.sv-article-cover')
        if cv: cv['src']=a['img']; cv.attrs.pop('srcset',None)
        if a.get('full') and not m.select_one('.sva-rail ul'):
            mn=n.find_parent(class_='sva-main')
            rail=BeautifulSoup('<aside aria-label="本頁內容" class="sva-rail"><p class="sva-rail-h">本頁內容</p><ul></ul></aside>','html.parser').aside
            g=m.select_one('.sva-grid')
            if g: g['class']=['sva-grid']; mn.insert_before(rail)
            else: LOG.append((pg,'no grid',''))
        if a.get('full') and m.select_one('.sva-rail ul'):
            ul=m.select_one('.sva-rail ul'); ul.clear()
            for i,h in enumerate(n.find_all('h2'),1):
                h['id']=f'sva-{i}'; ul.append(BeautifulSoup(f'<li data-hk="1"><a href="#sva-{i}">{h.get_text()}</a></li>','html.parser').li)
        i=ORDER.index(sl); pn=m.select_one('.sv-pn')
        hn=''
        if i>0: hn+=f'<a data-hk="1" href="~/news/{ORDER[i-1]}"><p class="sv-pn-k">← 上一篇</p><p class="sv-pn-t">{A[ORDER[i-1]]["title"]}</p></a>'
        if i<len(ORDER)-1: hn+=f'<a data-hk="1" class="sv-pn-next" href="~/news/{ORDER[i+1]}"><p class="sv-pn-k">下一篇 →</p><p class="sv-pn-t">{A[ORDER[i+1]]["title"]}</p></a>'
        if pn: pn.clear(); pn.append(BeautifulSoup(hn,'html.parser'))
        rc=m.select_one('.sva-rel-cards'); rc.clear(); rc.append(BeautifulSoup(''.join(card_html(x,pg) for x in related(sl)),'html.parser'))
        fixlinks(m,pg)
        for x in m.find_all(attrs={'data-dead':True}): 
            if x.parent and x.parent.name=='li' and x.parent.get_text(strip=True)==x.get_text(strip=True): x.parent.decompose()
            else: x.unwrap()
        for cr in m.select('.sva-crumb a')[1:2]: cr.string='所有文章'
        rest(s,pg); header_footer(s,pg); rep.append((pg,finish(s,pg,a['seo'],a['desc'],a)))
    rows=''.join(f'<li><a href="{rel(p,"index")}">{(A[p[5:]]["title"] if p[:5]=="news/" else (card.META if p=="card-terminal-testing" else static2.META[p])[0])}</a></li>' for p in STAT+['news/'+x for x in ORDER])
    os.makedirs(OUT+'/review',exist_ok=True); open(OUT+'/review/index.html','w').write('<!DOCTYPE html><html lang="zh-HK"><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>香港版審閱清單</title><body style="font:16px/1.9 sans-serif;max-width:760px;margin:24px auto;padding:0 16px"><h1>香港版審閱清單（38 頁）</h1><ol>'+rows.replace('href="./','href="../')+'</ol></body></html>')
    open(OUT+'/robots.txt','w').write('User-agent: *\nDisallow: /\n'); open(OUT+'/.nojekyll','w').write('')
    return rep
HREFS={'informationsecurity':{47:'~/pci-dss-consulting',48:'~/secucompliance'},'personaldata':{96:'~/pci-dss-consulting'},'technical-inspection':{99:'~/card-terminal-testing'},'index':{66:'~/card-terminal-testing'},'pci-3ds':{85:'~/pci-dss-consulting'}}
def listing(s):
    cards=s.main.select('.sv-news-card'); items=[c.find_parent(class_='w-dyn-item') or c for c in cards]
    par=items[0].parent; tpl=str(items[0]); [x.decompose() for x in items]
    for sl in ORDER:
        a=A[sl]; n=BeautifulSoup(tpl,'html.parser').find(True); c=n if 'sv-news-card' in n.get('class',[]) else n.select_one('.sv-news-card')
        c['data-topic']=a['topic']; c['data-tag']=a['cat']; im=c.find('img'); im['src']=a['img']; im.attrs.pop('srcset',None); im['alt']=''
        d=c.find('div',recursive=False); d.string=sl
        c.select_one('.svl-cat').string=a['cat']; c.select_one('.svl-cat').next_sibling.replace_with(zd(a['date']))
        for q,v in(('.sv-news-title',a['title']),('.sv-promo-sub',a['desc'])): c.select_one(q).string=v; c.select_one(q)['data-hk']='1'
        l=c.select_one('a.sv-news-more'); l['href']='~/news/'+sl; l['aria-label']=a['title']; par.append(n)
    b0=s.main.find('button',attrs={'data-topic':True}); ul=b0.find_parent('ul'); ul.clear()
    for k,n in(('', '全部'),('PCI DSS','PCI DSS'),('ASV','ASV 與技術檢測'),('PQC','後量子密碼'),('ISO','ISO 27001／27701')):
        c=sum(1 for x in A.values() if not k or x['topic']==k); ul.append(BeautifulSoup(f'<li><button aria-pressed="{"false" if k else "true"}" data-topic="{k}" type="button"><b>{n}</b><span>{c}</span></button></li>','html.parser'))
    for e in s.main.find_all('h1'): e.string='合規文章'
if __name__=='__main__':
    print(len(build()),'pages')
