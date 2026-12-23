import os

LINE = (
    "I didn't lose your left black trainer sock — I retired it early, "
    "unlike me, who you run at 2 a.m. on Quick Wash and call that rest."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
