import os

ENTRY = "I have caught every midnight tear, every puddle of drool, and every flailing sleep-punch since 2019, and you still flip me to the cool side like I am the one who changed."

MAX_CHARS = 280

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit("entry exceeds char limit: %d > %d" % (len(ENTRY), MAX_CHARS))
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
