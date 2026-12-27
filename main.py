"""Your alarm clock's excuse - a one-line entry."""

import os

ENTRY = "I rang in my dreams, hit snooze on myself, and woke up at your meeting — I'm so sorry, I learned it from you."


def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
