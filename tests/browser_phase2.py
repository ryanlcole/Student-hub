"""Loopback-only browser tests with synthetic state. No production requests."""
import argparse,json,threading,subprocess
from functools import partial
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
SIZES=[(320,568),(375,667),(667,375),(768,1024),(1366,768),(1920,1080)]
SECTIONS=['Home','Calendar','Tasks','Resources','Library','Inbox','Policies','Syllabi','Moderation','Admin','Companion','Lab','Career','Portfolio','Community','Social','Life','Literacy','Directory','Security','Pathfinder','Teacher']
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/'
    results=[]
    try:
        with sync_playwright() as pw:
            for engine in ('chromium','firefox','webkit'):
                try: browser=getattr(pw,engine).launch()
                except Exception as e: results.append({'engine':engine,'status':'BLOCKED','error':str(e)});continue
                for w,h in SIZES:
                    context=browser.new_context(viewport={'width':w,'height':h})
                    context.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
                    page=context.new_page();page.set_default_timeout(2500);errors=[]
                    page.goto(url)
                    page.wait_for_function("typeof store !== 'undefined'")
                    page.evaluate('store.profile.gpa=3.5;save();render()')
                    page.on('pageerror',lambda e:errors.append(str(e)))
                    for section in SECTIONS:
                        try:
                            page.goto(url+'#'+section)
                            page.locator('#main').wait_for()
                            page.wait_for_function("document.querySelector('#main').textContent.trim().length > 0")
                            # Hash alone is insufficient: inspect the application lexical tab.
                            page.wait_for_function('(s)=>tab===s',arg=section,timeout=2500)
                            actual=page.evaluate("typeof tab === 'undefined' ? null : tab")
                            assert actual==section,f'Expected {section}, rendered {actual}'
                            for theme in ('dark','light'):
                                if page.locator('body').evaluate("(e)=>e.classList.contains('light')")!=(theme=='light'): page.locator('#theme').click()
                                for zoom in ('zoom-value','zoom-in','zoom-out','zoom-value'):
                                    page.locator('#'+zoom).click()
                                    dims=page.evaluate("""() => { const r=id=>document.querySelector(id).getBoundingClientRect().toJSON();return { width:document.documentElement.scrollWidth, viewport:innerWidth, footer:r('#demo-footer'),gpa:r('#header-gpa'),header:r('.persistent-header'),nav:r('#nav') }; }""")
                                    assert dims['width']<=dims['viewport']+1,f'overflow {dims}'
                                    assert dims['footer']['top']>=0 and dims['footer']['bottom']<=h+1,f'footer {dims}'
                                    assert 0<=dims['gpa']['top']<h,f'GPA {dims}'
                                    assert page.locator('#header-gpa').inner_text()=='3.50'
                                    assert dims['nav']['bottom']<=dims['footer']['top']+1,f'nav/footer overlap {dims}'
                                    assert dims['header']['bottom']<=dims['nav']['top']+1,f'header/nav overlap {dims}'
                                    assert page.locator('#demo-footer').inner_text()=='For demonstration purposes only'
                                page.evaluate('window.scrollTo(0,document.body.scrollHeight)')
                                assert page.locator('#demo-footer').is_visible()
                                if section in ('Home','Lab','Portfolio','Teacher') and (w,h) in [(375,667),(667,375),(1366,768)]:
                                    page.evaluate('window.scrollTo(0,0)')
                                    page.screenshot(path=str(a.out/f'{engine}-{w}x{h}-{section}-{theme}.png'))
                            results.append(dict(engine=engine,viewport=[w,h],section=section,status='PASS'))
                        except Exception as e: results.append(dict(engine=engine,viewport=[w,h],section=section,status='FAIL',error=str(e)))
                    if errors: results.append(dict(engine=engine,viewport=[w,h],status='FAIL',page_errors=errors))
                    context.close()
                browser.close()
    finally:
        server.shutdown()
        (a.out/'results.json').write_text(json.dumps(results,indent=2))
    print({s:sum(r['status']==s for r in results) for s in ('PASS','FAIL','BLOCKED')})
    return int(any(r['status']!='PASS' for r in results))
if __name__=='__main__':raise SystemExit(main())
