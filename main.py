import os

ENTRY = (
    "At Friday's 6:04pm 'quick question,' you renamed my deck "
    "final_v7_REAL, presented slide 9 as yours, then asked why I "
    "looked tired — I wasn't tired, I was watching my name leave "
    "the room."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
