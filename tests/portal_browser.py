"""Portal integration suite. Requires Playwright Python and a browser, no provider keys.
PORTAL_BROWSER=chromium (default), firefox or webkit. CHROMIUM_PATH selects a Chromium
binary; otherwise Playwright's own browser build is used."""
import os
import shutil
from playwright.sync_api import sync_playwright

URL=os.environ.get('PORTAL_URL','http://127.0.0.1:8086/')
# Set CHROMIUM_PATH when chromium is not on PATH (e.g. a Playwright browser cache).
NAME=os.environ.get('PORTAL_BROWSER','chromium')
assert NAME in ('chromium','firefox','webkit'),NAME
CHROMIUM=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium')


def launch(pw,args=()):
    if NAME=='chromium':
        return pw.chromium.launch(executable_path=CHROMIUM,args=['--enable-unsafe-swiftshader',*args])
    return getattr(pw,NAME).launch()


with sync_playwright() as pw:
    browser=launch(pw)
    static=browser.new_page(java_script_enabled=False)
    static.goto(URL)
    assert static.locator('.highlights a').count()==6
    assert static.locator('#central li').count()==6
    assert static.locator('#central b').first.inner_text()=='Seletor de skills'
    assert 'SEO técnico' in static.inner_text('#projetos')
    static.close()
    preview=browser.new_page(viewport={'width':360,'height':760})
    preview.route('**/catalog.json*',lambda route:route.abort())
    def activity(route):
        url=route.request.url
        data=([{'tag_name':'v-test'}] if '/releases?' in url else
              {'sha':'123456789'} if '/commits/' in url else {'stargazers_count':7})
        route.fulfill(json=data,headers={'Access-Control-Allow-Origin':'*'})
    preview.route('https://api.github.com/**',activity)
    preview.goto(URL)
    preview.locator('#samples button').nth(1).click()
    preview.wait_for_selector('.workflow')
    assert 'udp_review' in preview.inner_text('#plan')
    assert preview.locator('.highlights a').count()==6
    preview.click('#activity')
    preview.wait_for_selector('#activity:enabled')
    assert '7 estrelas · Último commit 1234567 · Versão v-test' in preview.inner_text('#activity-data')
    preview.close()
    page=browser.new_page(reduced_motion='reduce')
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('console',lambda m:errors.append('console: '+m.text) if m.type=='error' else None)
    page.on('response',lambda r:errors.append(r.status) if r.status>=400 else None)
    page.set_default_timeout(6000)
    page.set_default_navigation_timeout(30000)
    import time
    started=time.time()
    page.goto(URL)
    try:
        page.wait_for_selector('.row',timeout=15000)
        print(f'{NAME}: catalog rendered in {time.time()-started:.1f} s')
    except Exception:
        print('Catalog did not render in',NAME,errors,page.inner_text('#count'))
        raise
    assert not page.evaluate("performance.getEntriesByType('resource').some(r=>r.name.includes('references.json'))")
    assert page.locator('.products strong').count()==4
    assert page.evaluate("document.querySelectorAll('main').length===1 && !!document.querySelector('main #results') && !!document.querySelector('main #studio')")
    page.keyboard.press('Tab')
    if NAME=='webkit' and page.evaluate("document.activeElement.className!=='skip'"):
        # Safari's Tab skips links unless full keyboard access is on; Option+Tab reaches them.
        page.reload()
        page.wait_for_selector('.row',timeout=15000)
        page.keyboard.press('Alt+Tab')
    assert page.evaluate("document.activeElement.className==='skip' && document.activeElement.getBoundingClientRect().top>=0")
    page.evaluate('document.fonts.ready')
    assert page.evaluate("document.fonts.check('16px Manrope')")
    assert page.locator('canvas').is_visible()
    if os.getenv('LAB_CAPTURE'):
        page.screenshot(path=os.environ['LAB_CAPTURE']+'/EloNext-Desktop.png')
    for width in [320,360,375,390,450,640,701,768,900,1024,1280,1440,1920]:
        page.set_viewport_size({'width':width,'height':850})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
        assert page.evaluate('''[...document.querySelectorAll('header a,header button,.hero .actions>*,aside button,.modes button')].every(el=>{
            const r=el.getBoundingClientRect()
            return r.width>0 && r.x>=0 && r.right<=innerWidth && el.scrollWidth<=el.clientWidth+1
        })'''),width
        if width<=390:
            assert page.evaluate("document.querySelector('.primary').offsetWidth===document.querySelector('#demo').offsetWidth")
        page.click('#help')
        page.keyboard.press('Escape')
        page.click('#demo')
        page.wait_for_selector('#log button:not(:text("Interromper"))')
        assert 'Three.js' in page.inner_text('#log')
        page.click('[data-mode=check]')
        page.fill('#goal','Crie 2 exemplos e valide o resultado')
        page.click('#send')
        page.get_by_text('3/3 critérios',exact=False).wait_for()
    # Ecosystem sections (portal/eco.js): planner demo, departments, indicators.
    page.set_viewport_size({'width':1280,'height':800})
    assert page.locator('#central li').count()==6
    assert page.locator('.facts div').count()==3
    page.locator('#samples .chip').nth(3).click()
    page.wait_for_selector('.workflow')
    assert page.locator('.ladder [aria-current=step]').inner_text()=='5'
    assert page.locator('.plan-grid section').count()==2
    page.locator('#samples .chip').nth(0).click()
    page.locator('.ladder li[aria-current=step]',has_text='1').wait_for()
    page.fill('#pgoal','zzqx');page.click('#planner button')
    page.get_by_text('Nenhum departamento reconhecido',exact=False).wait_for()
    page.locator('.dep-list button').nth(6).click()
    assert page.locator('.dep-list [aria-pressed=true]').count()==1
    assert page.locator('.dep-panel .chips a').count()==20
    page.locator('.dep-panel .chips a').first.click()
    page.wait_for_selector('dialog[open]')
    assert page.url.split('#')[1].startswith('ficha=skills')
    page.keyboard.press('Escape')
    # Public layer: integrations and areas, never test results or internal diagnostics.
    assert page.locator('#compat .verified li').count()>=1
    assert page.locator('#compat .developing li').count()>=1
    assert page.locator('#services section').count()==6
    assert page.locator('#suites, #indicadores').count()==0
    body=page.inner_text('body')
    for word in ['reprovada','não executada','Pendências','nota média']:
        assert word not in body, word
    for width in [320,390]:
        page.set_viewport_size({'width':width,'height':760})
        page.locator('#samples .chip').nth(3).click()
        page.wait_for_selector('.workflow')
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
    page.set_viewport_size({'width':320,'height':760})
    page.click('nav a[href="#projetos"]')
    assert page.locator('.products > section').count()>=4
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    for panel in ['library','saved','compare','runs','home']:
        page.click(f'[data-panel="{panel}"]')
        assert page.locator('aside [aria-current=true]').get_attribute('data-panel')==panel
        if panel in ['compare','runs']:
            page.keyboard.press('Escape')
    page.reload()  # Firefox restores form fields on reload: filters must start clean
    page.wait_for_selector('.row',timeout=15000)
    assert page.input_value('#scope')=='all'
    page.set_viewport_size({'width':1280,'height':800})
    print('13 viewports OK')
    page.click('[data-mode=chat]')
    page.fill('#goal','Android')
    page.click('#send')
    page.get_by_text('Processando',exact=True).wait_for(state='hidden',timeout=35000)
    assert 'Falha' not in page.inner_text('#state')
    page.click('[data-panel=runs]')
    assert 'Conversa' in page.inner_text('#detail')
    page.click('#close')
    page.click('nav a[href="#acervo"]')
    page.select_option('#scope','external')
    page.wait_for_selector('article')
    page.locator('.row').first.click()
    target=page.url
    assert '#ficha=' in target
    page.reload()
    page.wait_for_selector('dialog[open]')
    assert '/blob/' in page.locator('dialog a').first.get_attribute('href')
    page.click('#close')
    page.select_option('#scope','local')
    page.click('[value=plugins]')
    assert page.locator('article').count()==9
    for i in range(2):
        page.locator('.row').nth(i).click()
        page.get_by_text('Adicionar à comparação',exact=True).click()
        if not i:
            page.get_by_text('Favoritar',exact=True).click()
            page.select_option('dialog select','5')
        page.click('#close')
    page.click('#compare')
    assert page.locator('.comparison').count()==2
    page.click('#close')
    page.reload()
    page.wait_for_selector('article')
    page.click('#favorites')
    assert page.locator('article').count()==1
    assert '★ 5' in page.inner_text('#results')
    page.click('#reset')
    page.fill('#query','<script>test</script>')
    assert page.locator('article').count()==0
    page.fill('#query','')
    page.click('#more')
    assert page.locator('article').count()==48
    assert not errors,errors
    print('Detail URLs, chat or fallback, dashboard, filters, pagination, comparison, favorites and ratings OK')
    browser.close()

    b=launch(pw,['--disable-webgl'])
    t=b.new_page(viewport={'width':360,'height':800})
    t.set_default_timeout(5000)
    t.route('**/discovery/references.json',lambda r:r.abort())
    t.goto(URL)
    assert t.locator('canvas').is_hidden()
    if os.getenv('LAB_CAPTURE'):
        t.evaluate('document.fonts.ready')
        t.screenshot(path=os.environ['LAB_CAPTURE']+'/EloNext-Mobile.png')
    if os.getenv('LAB_CAPTURE'):
        t.click('nav a[href="#projetos"]')
        t.locator('#projetos').screenshot(path=os.environ['LAB_CAPTURE']+'/Portfolio.png')
    t.click('nav a[href="#acervo"]')
    t.click('#load')
    t.get_by_text('Referências indisponíveis.',exact=False).wait_for()
    t.fill('#query','threejs')
    t.locator('article').first.wait_for()
    t.unroute('**/discovery/references.json')
    t.click('#load')
    t.locator('#load').wait_for(state='hidden')
    t.click('[data-mode=chat]');t.fill('#goal','android');t.click('#send')
    t.get_by_text('Modelo indisponível.',exact=False).wait_for()
    print('Fallback static background, offline reference failure, retry and chat search OK ('+NAME+')')
    b.close()
