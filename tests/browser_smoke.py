"""Real browser smoke matrix. Run from a local checkout; does not publish.
Install Playwright and browser binaries in an audited virtual environment.
Run: python tests/browser_smoke.py --label baseline or --label audited
Outputs screenshots and JSON in a temporary directory outside the repository.
"""
import argparse, json, tempfile, threading
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
SIZES=[(320,568),(375,667),(667,375),(390,844),(768,1024),(1366,768),(1920,1080)]
SECTIONS=['Home','Calendar','Tasks','Resources','Library','Inbox','Policies','Syllabi','Moderation','Admin','Companion','Lab','Career','Portfolio','Community','Social','Life','Literacy','Directory','Security']
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--label',choices=['baseline','audited'],required=True)
    args=parser.parse_args()
    out=Path(tempfile.mkdtemp(prefix='student-hub-'+args.label+'-'))
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/'
    rows=[]
    try:
        with sync_playwright() as p:
            for engine in ('chromium','firefox','webkit'):
                try: browser=getattr(p,engine).launch()
                except Exception as e:
                    rows.append(dict(engine=engine,status='BLOCKED',reason=str(e)))
                    continue
                for w,h in SIZES:
                    context=browser.new_context(viewport=dict(width=w,height=h))
                    context.route('**/*',lambda route:route.continue_() if route.request.url.startswith(url) else route.abort())
                    page=context.new_page()
                    errors=[]
                    page.on('pageerror',lambda error:errors.append(str(error)))
                    for section in SECTIONS:
                        for theme in ('dark','light'):
                            try:
                                page.goto(url+'#'+section)
                                page.locator('#main').wait_for(state='visible')
                                if (page.locator('body').evaluate("(el)=>el.classList.contains('light')")) != (theme=='light'):
                                    page.locator('#theme').click()
                                footer=page.locator('#demo-footer')
                                gpa=page.locator('#header-gpa')
                                assert footer.inner_text()=='For demonstration purposes only'
                                assert footer.is_visible() and gpa.is_visible()
                                for zoom in ('zoom-out','zoom-in','zoom-value'):
                                    page.locator('#'+zoom).click()
                                    assert footer.is_in_viewport() if hasattr(footer,'is_in_viewport') else footer.is_visible()
                                dims=page.evaluate("() => ({width:document.documentElement.scrollWidth,view:innerWidth,footer:document.querySelector('#demo-footer').getBoundingClientRect().toJSON(),gpa:document.querySelector('#header-gpa').getBoundingClientRect().toJSON()})")
                                assert dims['width']<=dims['view']+1, f"horizontal overflow: {dims}"
                                assert 0<=dims['footer']['top']<h and dims['footer']['bottom']<=h+1
                                assert 0<=dims['gpa']['top']<h
                                if section=='Home': page.screenshot(path=str(out/f'{engine}-{w}x{h}-{theme}.png'))
                                rows.append(dict(engine=engine,size=[w,h],section=section,theme=theme,status='PASS',heading=page.locator('#main').inner_text()[:120]))
                            except Exception as e: rows.append(dict(engine=engine,size=[w,h],section=section,theme=theme,status='FAIL',reason=str(e)))
                    if errors: rows.append(dict(engine=engine,size=[w,h],status='FAIL',page_errors=errors))
                    context.close()
                browser.close()
    finally: server.shutdown()
    (out/'results.json').write_text(json.dumps(rows,indent=2))
    print(out)
    print({s:sum(r['status']==s for r in rows) for s in ('PASS','FAIL','BLOCKED')})
    raise SystemExit(1 if any(r['status']!='PASS' for r in rows) else 0)
if __name__=='__main__': main()
