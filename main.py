import os

TEXT = (
    "Your 'where are you?' text just worked better than my three alarms combined. "
    "Sorry, boss: awake now, dressed in four minutes, there by 11."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
