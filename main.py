import os

LINE = "You called us 'a family' while denying my leave to see my actual family — funny how I'm only adopted for overtime."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    assert text.strip()


if __name__ == "__main__":
    main()
