import os

LINE = "Bailiff, Why Is the Judge in Our Group Chat?"

# Gate: one name, 1-140 characters.
assert 1 <= len(LINE) <= 140 and LINE.strip()
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
