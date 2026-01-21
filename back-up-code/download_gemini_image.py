import json
import requests
import os

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Referer": "https://gemini.google.com/",
}

OUTPUT_DIR = "images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

with open("gemini_images.json", "r", encoding="utf-8") as f:
    images = json.load(f)

print(f"Found {len(images)} images")

for item in images:
    url = item["src"]
    idx = item["index"]

    filename = os.path.join(OUTPUT_DIR, f"gemini_{idx:03}.png")

    print("Downloading:", filename)
    r = requests.get(url, headers=HEADERS, timeout=30)

    if r.status_code != 200 or len(r.content) < 10000:
        print("❌ Failed:", url)
        continue

    with open(filename, "wb") as f:
        f.write(r.content)

print("Done ✅")
