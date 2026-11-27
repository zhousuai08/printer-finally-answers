import os
LINE = "Paper jam on page 47, toner at 3%, and you still hit print on a 200-page deck at 5pm. I am not broken. I am on strike."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
