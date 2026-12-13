import os

ENTRY = (
    "You moved my father's funeral to 'async' in the 9:03 calendar invite, "
    "Pak Dimas, then marked me 'unresponsive' before 14 people in the "
    "9:15 standup, on camera, for grieving offline."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
