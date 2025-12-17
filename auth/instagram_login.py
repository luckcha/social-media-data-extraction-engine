from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    ctx = browser.new_context()
    page = ctx.new_page()
    page.goto('https://www.instagram.com/accounts/login/')
    input('Login manually, then press ENTER...')
    ctx.storage_state(path='storage_state.json')
    browser.close()
