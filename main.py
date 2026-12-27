import os
LINE = "I rang in my dreams, hit snooze on myself, and woke up at your meeting — I'm so sorry, I learned it from you."
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
if __name__ == "__main__":
    main()

# Entry writes /output/entry.txt per brief.
