import os

ENTRY = (
    "Shake parboiled potatoes in hot oil for 37 seconds to rough up their edges; "
    "they roast glass-crisp and crackling, and Grandad still guards the best one with his fork."
)


def validate_length(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    return text


def validate_one_line(text):
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-empty line")
    return text


def main():
    validate_one_line(validate_length(ENTRY))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
