# module placeholder
import os
from config.settings import HASHTAGS, POST_LIMIT

def get_next_hashtag():
    file = "hashtag_index.txt"

    if not os.path.exists(file):
        with open(file, "w") as f:
            f.write("0")

    index = int(open(file).read().strip())
    hashtag = HASHTAGS[index]
    next_index = (index + 1) % len(HASHTAGS)

    with open(file, "w") as f:
        f.write(str(next_index))

    return hashtag


def scrape_hashtag(page, hashtag):
    page.goto(f"https://www.instagram.com/explore/tags/{hashtag}/")
    page.wait_for_timeout(3000)

    posts = set()
    for _ in range(30):
        for a in page.locator("a[href*='/p/'], a[href*='/reel/']").all():
            href = a.get_attribute("href")
            if href:
                posts.add("https://www.instagram.com" + href.split("?")[0])

        page.mouse.wheel(0, 5000)
        page.wait_for_timeout(800)

        if len(posts) >= POST_LIMIT:
            break

    return list(posts)
