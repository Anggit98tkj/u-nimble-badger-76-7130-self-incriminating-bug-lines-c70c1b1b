import os

ENTRY = "Bug: baby monitor went silent at 3am after I turned its volume down so she wouldn't wake me"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
