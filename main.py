import os

ENTRY = "Sorry I missed the 9 AM call — my calendar said '9 AM' and my brain read it as a suggestion, not a time."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(ENTRY)
