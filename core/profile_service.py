# module placeholder
import csv
import json
import requests
from config.settings import USER_AGENT, X_IG_APP_ID, STORAGE_STATE, CSV_FILE

SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": USER_AGENT,
    "X-IG-App-ID": X_IG_APP_ID
})

def load_cookies():
    with open(STORAGE_STATE, "r", encoding="utf-8") as f:
        data = json.load(f)

    return {c["name"]: c["value"] for c in data.get("cookies", [])}


def get_profile(username, cookies):
    url = f"https://i.instagram.com/api/v1/users/web_profile_info/?username={username}"
    try:
        r = SESSION.get(url, cookies=cookies, timeout=20)
        if r.status_code == 200:
            return r.json().get("data", {}).get("user")
    except:
        pass
    return None


def save_to_csv(profile):
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if f.tell() == 0:
            writer.writerow(["username", "profile_url", "followers", "following", "posts", "category"])

        writer.writerow([
            profile["username"],
            f"https://instagram.com/{profile['username']}",
            profile.get("edge_followed_by", {}).get("count", 0),
            profile.get("edge_follow", {}).get("count", 0),
            profile.get("edge_owner_to_timeline_media", {}).get("count", 0),
            profile.get("category_name", "")
        ])
