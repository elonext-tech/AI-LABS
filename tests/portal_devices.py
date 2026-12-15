"""Portal on emulated phones and tablets (Playwright device profiles: viewport, scale,
touch and user agent). Emulation, not real hardware: results are reported as such.
Requires Playwright Python with the Chromium and WebKit builds."""
import os
from playwright.sync_api import sync_playwright

URL = os.environ.get('PORTAL_URL', 'http://127.0.0.1:8086/')
DEVICES = [('chromium', 'Pixel 7'), ('chromium', 'Galaxy S9+'), ('webkit', 'iPhone 15'),
           ('webkit', 'iPhone SE'), ('webkit', 'iPad Mini')]

with sync_playwright() as pw:
    for engine, device in DEVICES:
        browser = getattr(pw, engine).launch()
        page = browser.new_context(**pw.devices[device]).new_page()
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('console', lambda m: errors.append('console: ' + m.text) if m.type == 'error' else None)
        page.on('response', lambda r: errors.append(r.status) if r.status >= 400 else None)
        page.set_default_timeout(15000)
        page.set_default_navigation_timeout(30000)
        page.goto(URL)
        page.wait_for_selector('.row')
        page.wait_for_selector('#central li')
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), device
        page.tap('#samples .chip >> nth=4')
        page.wait_for_selector('.workflow')
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), device
        page.tap('.dep-list button >> nth=3')
        assert page.locator('.dep-panel .chips a').count() == 20
        page.fill('#query', 'three')
        page.locator('#results article').first.wait_for()
        page.tap('#results article .row >> nth=0')
        page.wait_for_selector('dialog[open]')
        page.tap('#close')
        page.tap('nav a[href="#integracoes"]')
        assert page.locator('#compat li').count() >= 5
        page.tap('nav a[href="#projetos"]')
        assert page.locator('.products > section').count() >= 4
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), device
        assert not errors, (device, errors)
        print(f'{device} ({engine}, emulated) OK')
        browser.close()
