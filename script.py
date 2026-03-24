import os
import shutil
from datetime import datetime
from PIL import Image
from PIL.ExifTags import TAGS
import hashlib

SOURCE = "input"
DEST = "output"

EXTENSIONS = (".jpg", ".jpeg", ".png", ".mp4", ".mov")

def get_date_taken(path):
    try:
        image = Image.open(path)
        exif = image._getexif()
        if exif:
            for tag, value in exif.items():
                if TAGS.get(tag) == "DateTimeOriginal":
                    return datetime.strptime(value, "%Y:%m:%d %H:%M:%S")
    except:
        pass
    return datetime.fromtimestamp(os.path.getmtime(path))

def get_hash(path):
    with open(path, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

# 🔥既存ファイルのハッシュも取得
def load_existing_hashes():
    hashes = set()
    for root, dirs, files in os.walk(DEST):
        for file in files:
            path = os.path.join(root, file)
            try:
                hashes.add(get_hash(path))
            except:
                pass
    return hashes

def organize():
    seen_files = load_existing_hashes()  # ←ここ重要

    for root, dirs, files in os.walk(SOURCE):
        for file in files:
            if not file.lower().endswith(EXTENSIONS):
                continue

            path = os.path.join(root, file)

            file_hash = get_hash(path)

            if file_hash in seen_files:
                print("⏩ 完全重複スキップ:", file)
                continue

            seen_files.add(file_hash)

            date = get_date_taken(path)
            folder = date.strftime("%Y-%m")
            new_folder = os.path.join(DEST, folder)

            os.makedirs(new_folder, exist_ok=True)

            count = len(os.listdir(new_folder)) + 1
            ext = os.path.splitext(file)[1]
            new_name = f"{date.strftime('%Y-%m-%d')}_{count:03}{ext}"

            shutil.copy2(path, os.path.join(new_folder, new_name))

            print("✅ 整理:", new_name)

    print("🎉 完了！")

if __name__ == "__main__":
    organize()