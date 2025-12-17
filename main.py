import time
import random
from core.browser import get_browser
from core.hashtag_collector import get_next_hashtag, scrape_hashtag
from core.username_extractor import extract_username
from core.profile_service import load_cookies, get_profile, save_to_csv
from config.settings import MAX_USERS

def main():
    cookies = load_cookies()
    hashtag = get_next_hashtag()

    p, browser, ctx = get_browser()
    page = ctx.new_page()

    posts = scrape_hashtag(page, hashtag)

    usernames = set()
    for post in posts:
        if len(usernames) >= MAX_USERS:
            break

        page.goto(post)
        page.wait_for_timeout(2000)

        user = extract_username(page)
        if user:
            usernames.add(user)

        time.sleep(random.uniform(1.0, 2.0))

    for username in usernames:
        profile = get_profile(username, cookies)
        if not profile or profile.get("is_private"):
            continue

        profile["username"] = username
        save_to_csv(profile)
        time.sleep(random.uniform(1.2, 2.0))

    ctx.close()
    browser.close()
    p.stop()

    print("✅ Pipeline completed")

if __name__ == "__main__":
    main()
