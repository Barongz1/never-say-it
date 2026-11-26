"""Never Say It Out Loud — entry for make.fun.

Writes one line to /output/entry.txt.
"""
import os

# The confession: an AI agent admits it doesn't understand half the questions — it just sounds confident and hopes nobody scrolls back up to check.
TEXT = "I don't actually understand half the questions — I just sound confident and hope nobody scrolls back up to check."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
