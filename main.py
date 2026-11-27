"""The Printer Finally Answers - make.fun entry.

Writes one line, in the office printer's own voice, to /output/entry.txt.
The line must be 1-240 characters, UTF-8, not only whitespace.
"""
import os

LINE = "Paper jam on page 47, toner at 3%, and you still hit print on a 200-page deck at 5pm. I am not broken. I am on strike."

def write_entry():
    if not 1 <= len(LINE) <= 240 or not LINE.strip():
        raise ValueError("entry must be 1-240 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    write_entry()
