"""Manual integration suite. Requires Playwright Python and Chromium, no provider keys."""
import os
import shutil
from playwright.sync_api import sync_playwright

URL=os.environ.get('PORTAL_URL','http://127.0.0.1:8086/')
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=shutil.which('chromium'),
                               args=['--enable-unsafe-swiftshader'])
    page=browser.new_page(reduced_motion='reduce')
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('response',lambda r:errors.append(r.status) if r.status>=400 else None)
    page.set_default_timeout(6000)
    page.goto(URL)
    page.wait_for_selector('.row')
    assert not page.evaluate("performance.getEntriesByType('resource').some(r=>r.name.includes('references.json'))")
    assert page.locator('.products strong').count()==3
    page.evaluate('document.fonts.ready')
    assert page.evaluate("document.fonts.check('16px Manrope')")
    assert page.locator('canvas').is_visible()
    if os.getenv('LAB_CAPTURE'):
        page.screenshot(path=os.environ['LAB_CAPTURE']+'/EloNext-Desktop.png')
    for width in [320,360,375,390,450,640,701,768,900,1024,1280,1440,1920]:
        page.set_viewport_size({'width':width,'height':850})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
        page.click('#help')
        page.keyboard.press('Escape')
        page.click('#demo')
        page.wait_for_selector('#log button:not(:text("Interromper"))')
        assert 'Three.js' in page.inner_text('#log')
        page.click('[data-mode=check]')
        page.fill('#goal','Crie 2 exemplos e valide o resultado')
        page.click('#send')
        page.get_by_text('3/3 critérios',exact=False).wait_for()
    print('13 viewports OK')
    page.click('[data-mode=chat]')
    page.fill('#goal','Android')
    page.click('#send')
    page.get_by_text('Processando',exact=True).wait_for(state='hidden',timeout=35000)
    assert 'Falha' not in page.inner_text('#state')
    page.click('[data-panel=runs]')
    assert 'Conversa' in page.inner_text('#detail')
    page.click('#close')
    page.click('a[href="#acervo"].primary')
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
    assert '★ 5' in page.inner_text('main')
    page.click('#reset')
    page.fill('#query','<script>test</script>')
    assert page.locator('article').count()==0
    page.fill('#query','')
    page.click('#more')
    assert page.locator('article').count()==48
    assert not errors,errors
    print('Detail URLs, chat or fallback, dashboard, filters, pagination, comparison, favorites and ratings OK')
    browser.close()

    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-webgl'])
    t=b.new_page(viewport={'width':360,'height':800})
    t.set_default_timeout(5000)
    t.route('**/discovery/references.json',lambda r:r.abort())
    t.goto(URL)
    assert t.locator('canvas').is_hidden()
    if os.getenv('LAB_CAPTURE'):
        t.evaluate('document.fonts.ready')
        t.screenshot(path=os.environ['LAB_CAPTURE']+'/EloNext-Mobile.png')
    t.click('a.primary')
    t.click('#load')
    t.get_by_text('Referências indisponíveis.',exact=False).wait_for()
    t.fill('#query','threejs')
    t.locator('article').first.wait_for()
    t.unroute('**/discovery/references.json')
    t.click('#load')
    t.locator('#load').wait_for(state='hidden')
    t.click('[data-mode=chat]');t.fill('#goal','android');t.click('#send')
    t.get_by_text('Modelo indisponível.',exact=False).wait_for()
    print('Fallback static background, offline reference failure, retry and chat search OK')
    b.close()
