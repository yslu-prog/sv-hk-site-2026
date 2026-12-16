import json,glob,os,re
from bs4 import BeautifulSoup
R='/tmp/claude-tool-results/3b0df275-29ee-5f48-8dc6-b942b620d5a7/'
for f in glob.glob(R+'*17974281*.json'):
    d=json.load(open(f)); u=d['metadata']['url']
    p=u.split('/zh-hant')[1].strip('/') or 'index'
    open('/home/claude/hk/src/'+p.replace('/','__')+'.html','w').write(d['rawHtml'])
