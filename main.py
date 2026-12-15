import os

ENTRY = "3:07 AM status: portfolio flat. Your ex's coin is up 40%. I didn't buy it — I just wanted you to know my restraint personally."


def main():
    # The gate allows at most 140 characters; fail loudly instead of
    # silently shipping an over-long status line if ENTRY ever changes.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
