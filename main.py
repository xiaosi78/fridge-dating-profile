import os

ENTRY = "I keep his wilting kale, four mustards, expired yogurt, and a mystery container from March; he opens me at 2 a.m. hoping love appeared, so please date him before I file for emancipation."


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
