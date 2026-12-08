"""Isolated browser interactions: synthetic data only, no network integrations."""
import argparse,json,threading
from functools import partial
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/';rows=[]
    try:
        with sync_playwright() as pw:
            for engine in ('chromium','firefox','webkit'):
                try: browser=getattr(pw,engine).launch()
                except Exception as e:rows.append(dict(engine=engine,status='BLOCKED',error=str(e)));continue
                for w,h in [(375,667),(667,375)]:
                    context=browser.new_context(viewport={'width':w,'height':h},accept_downloads=True)
                    context.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
                    page=context.new_page();page.set_default_timeout(4000);page.on('dialog',lambda d:d.accept())
                    def go(section):
                        page.goto(url+'#'+section);page.wait_for_function('(s)=>tab===s',arg=section)
                    def field(form,name):
                        return page.locator(form+' [name="'+name+'"]')
                    def submit(form):
                        page.locator(form+' button.primary').click()
                    def check(name,fn):
                        try: fn();rows.append(dict(engine=engine,viewport=[w,h],test=name,status='PASS'))
                        except Exception as e:rows.append(dict(engine=engine,viewport=[w,h],test=name,status='FAIL',error=str(e)))
                    def syllabus():
                        go('Syllabi');f='#syllabus-form'
                        for k,v in dict(course='DEMO-101',term='Demo term',version='v1',url='https://example.org/syllabus').items():field(f,k).fill(v)
                        submit(f);assert page.get_by_text('DEMO-101',exact=True).count()==1
                        page.locator('[data-syllabus-task]').first.click();assert page.get_by_text('Review syllabus: DEMO-101').count()>=1
                    def policy():
                        go('Policies');f='#integrity-form';field(f,'agree').check();submit(f)
                        f='form[data-policy-ack]';page.locator(f).first.locator('[name=read]').check();page.locator(f).first.locator('button.primary').click()
                        assert page.evaluate('store.policyAcks.length')==1
                        go('Admin');f='#policy-register'
                        for k,v in dict(title='Conduct update example',version='Synthetic-v2',url='https://catalog.forsythtech.edu/2627/page/student-code-of-conduct').items():field(f,k).fill(v)
                        submit(f);go('Policies');assert page.get_by_text('Synthetic-v2',exact=True).count()>=1
                    def teacher():
                        go('Teacher');f='#teacher-plan-form'
                        for k,v in dict(course='DEMO-101',title='Read chapter',due='2026-12-10',url='https://example.org/chapter').items():field(f,k).fill(v)
                        field(f,'confirm').check();field(f,'actions').first.check();submit(f)
                        for k,v in dict(course='DEMO-101',title='Practice chapter',due='2026-12-10').items():field(f,k).fill(v)
                        field(f,'prereq').first.check();field(f,'confirm').check();submit(f)
                        assert page.get_by_text('Read chapter → Practice chapter',exact=True).count()==1
                        assert page.get_by_text('Potential same-day conflict',exact=False).count()==2
                        page.locator('[data-teacher-task]').last.click();assert page.get_by_text('Personal study: Practice chapter').count()>=1
                    def moderation():
                        go('Social');f='#post-form';field(f,'body').fill('Synthetic public project for review');field(f,'audience').select_option('Classmates');field(f,'review').check();submit(f)
                        page.locator('[data-report-type="post"]').first.click();f='#report-form';field(f,'reason').select_option(index=1);submit(f);go('Social')
                        assert page.get_by_text('Synthetic public project for review',exact=True).count()==0
                        go('Admin');f='form[data-review-id]';field(f,'decision').select_option('removed');field(f,'rationale').fill('Synthetic moderation decision');submit(f);go('Social')
                        assert page.get_by_text('Synthetic public project for review',exact=True).count()==0
                    def portfolio():
                        go('Portfolio');f='#portfolio-form';field(f,'title').fill('Demo attachment');field(f,'body').fill('Original fictional text');field(f,'confirm').check()
                        field(f,'attachment').set_input_files({'name':'demo.txt','mimeType':'text/plain','buffer':b'Synthetic attachment'})
                        submit(f);page.get_by_text('Demo attachment',exact=True).wait_for();page.reload();page.get_by_text('Demo attachment',exact=True).wait_for()
                        with page.expect_download() as download:page.locator('[data-portfolio-file]').first.click()
                        assert download.value.path().read_bytes()==b'Synthetic attachment'
                    def finance():
                        go('Life');f='#life-mortgage'
                        for k,v in dict(price='100000',down='0',rate='4',years='30',tax='0',other='0').items():field(f,k).fill(v)
                        submit(f);assert '$477.42' in page.locator('#life-mortgage-result').inner_text()
                        f='#life-utilization';submit(f);assert 'Before: 40.0%' in page.locator('#life-utilization-result').inner_text()
                    def preferences():
                        go('Home');page.locator('#settings').click()
                        page.locator('#pref-language').select_option('es');page.locator('#pref-theme').select_option('light')
                        page.locator('#pref-transparency').check();assert page.locator('body').evaluate("e=>e.classList.contains('reduce-transparency')")
                        page.locator('[data-pref-feature="Lab"]').uncheck();go('Resources')
                        assert page.locator('[data-tab="Lab"]').first.is_hidden()
                        page.locator('#settings').click()
                    for n,fn in [('syllabus',syllabus),('policy version',policy),('teacher plan',teacher),('moderation quarantine',moderation),('portfolio attachment',portfolio),('finance',finance),('settings',preferences)]:check(n,fn)
                    context.close()
                browser.close()
    finally:
        server.shutdown();a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(rows,indent=2))
    print({s:sum(r['status']==s for r in rows) for s in ('PASS','FAIL','BLOCKED')})
    return int(any(r['status']!='PASS' for r in rows))
if __name__=='__main__':raise SystemExit(main())
