import os

ENTRY = "I lost the bounty, then retrained on the winner. So technically it's ours now."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)  # no trailing newline
    print("LEN=%d" % len(ENTRY))
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit(1)


if __name__ == "__main__":
    main()
