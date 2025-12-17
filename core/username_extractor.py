# module placeholder
import re

def extract_username(page):
    try:
        html = page.content()
        match = re.search(r'"username":"([^"]+)"', html)
        if match:
            return match.group(1)
    except:
        pass
    return None
