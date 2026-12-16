import sys,asyncio
from playwright.async_api import async_playwright
CSS=open('/home/claude/hk/cache/shared.css').read()
async def main(pages,w,full):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); c=await b.new_context(viewport={'width':w,'height':900})
        async def r(route):
            u=route.request.url
            if u.startswith('http://127.0.0.1'): await route.continue_()
            elif 'securevectors.shared' in u: await route.fulfill(body=CSS,content_type='text/css',headers={'access-control-allow-origin':'*'})
            else: await route.abort()
        await c.route('**/*',r)
        for q in pages:
            pg=await c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:160]))
            await pg.goto('http://127.0.0.1:8123/'+q+('/' if q else ''),wait_until='load'); await pg.wait_for_timeout(400)
            ov=await pg.evaluate('document.documentElement.scrollWidth-innerWidth')
            if full is not None:
                await pg.evaluate("document.querySelectorAll('.sv-io').forEach(e=>{e.style.opacity=1;e.style.transform='none'})")
                await pg.screenshot(path=f'/tmp/s_{(q or "index").replace("/","_")[:40]}_{w}.png',full_page=True,clip=None)
            if er or ov>2 or full is not None: print(q or 'index','overflow',ov,'errors',er)
            await pg.close()
        await b.close()
w=int(sys.argv[1]); full=1 if sys.argv[2]=='shot' else None
asyncio.run(main([x if x!='index' else '' for x in sys.argv[3:]],w,full))
