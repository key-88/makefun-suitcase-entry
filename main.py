import os

ENTRY = "You sat on me to close me, then blamed the zipper for screaming."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
