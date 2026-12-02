import os
import json

SLIDES_DIR = "slides"
OUT_FILE = "slides-bundle.js"

bundle = {}

if not os.path.isdir(SLIDES_DIR):
    raise SystemExit("Не найдена папка slides/. Запустите скрипт из корня проекта.")

for name in sorted(os.listdir(SLIDES_DIR)):
    if not name.endswith(".md"):
        continue
    path = os.path.join(SLIDES_DIR, name)
    with open(path, "r", encoding="utf-8") as f:
        bundle[name] = f.read()

with open(OUT_FILE, "w", encoding="utf-8") as f:
    f.write("/* Автоматически сгенерировано make_bundle.py. Не редактировать вручную. */\n")
    f.write("window.SLIDES_BUNDLE = ")
    f.write(json.dumps(bundle, ensure_ascii=False, indent=2))
    f.write(";\n")

print(f"OK: {OUT_FILE} ({len(bundle)} файлов, {os.path.getsize(OUT_FILE)} байт)")