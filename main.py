"""Writes the entry text to /output/entry.txt (make.fun gate format)."""
import os

ENTRY = "12:04 a.m. You flipped me to the cool side three times — commit to a side, or I'm filing for custody of the blanket."

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
print(ENTRY)
