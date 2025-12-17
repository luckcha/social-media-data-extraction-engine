# module placeholder
from playwright.sync_api import sync_playwright
from config.settings import HEADLESS, STORAGE_STATE, USER_AGENT

def get_browser():
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=HEADLESS)

    context = browser.new_context(
        storage_state=STORAGE_STATE,
        user_agent=USER_AGENT,
        viewport={"width": 1300, "height": 900}
    )

    return p, browser, context
