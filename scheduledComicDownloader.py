#! python3
# scheduledComicDownloader.py

import requests
import os
import json

# --- YOUR SAVE LOCATION ---
SAVE_FOLDER = r"D:\Learn\Python\Books\2 Automate the Boring Stuff with Python — Al Sweigart\Projects\Chapter 15\Scheduled Web Comic Downloader"
TRACK_FILE = os.path.join(SAVE_FOLDER, "last_downloaded.txt")

COMIC_JSON_URL = "https://xkcd.com/info.0.json"

# Ensure folder exists
os.makedirs(SAVE_FOLDER, exist_ok=True)

# Get latest comic info
res = requests.get(COMIC_JSON_URL)
res.raise_for_status()
comicData = res.json()

latest_num = comicData['num']
img_url = comicData['img']
title = comicData['safe_title']

# Read last downloaded number
if os.path.exists(TRACK_FILE):
    with open(TRACK_FILE, 'r') as f:
        last_downloaded = int(f.read())
else:
    last_downloaded = 0

# Compare
if latest_num > last_downloaded:
    print(f"New comic found: {title}")

    img_res = requests.get(img_url)
    img_res.raise_for_status()

    file_path = os.path.join(SAVE_FOLDER, f"xkcd_{latest_num}.png")

    with open(file_path, 'wb') as f:
        f.write(img_res.content)

    with open(TRACK_FILE, 'w') as f:
        f.write(str(latest_num))

    print("Comic downloaded successfully.")
else:
    print("No new comic today.")
