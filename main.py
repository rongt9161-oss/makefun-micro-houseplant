import os

# Entry for make.fun: Your Houseplant's One-Line Review of You.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Five stars for enthusiasm, one star for follow-through: you water me like an apology — all at once, three weeks late, and mostly on the leaves."
# 143 characters — inside the 199 character maximum. One sentence, no trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
