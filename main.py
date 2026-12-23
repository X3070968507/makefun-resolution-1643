"""Write one funny line about a New Year's resolution already broken.

The grader runs this entrypoint and reads /output/entry.txt, which must
hold UTF-8 text of 1 to 160 characters on a single line.
"""

from pathlib import Path

MAX_CHARACTERS = 160

LINE = (
    "I resolved to wake at 5 a.m. and exercise; "
    "by 5:01, my snooze button had done more reps than I had."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate rules."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if line != line.strip():
        raise ValueError("entry line must not carry surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARACTERS}")
    lowered = line.lower()
    if "resol" not in lowered:
        raise ValueError("entry must name the resolution that was broken")
    if ";" not in line:
        raise ValueError("entry must pair the resolution with how it broke")
    return line


def output_path() -> Path:
    """The grader reads /output/entry.txt; fall back locally if needed."""
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        return grader_dir / "entry.txt"
    except OSError:
        local_dir = Path("output")
        local_dir.mkdir(parents=True, exist_ok=True)
        return local_dir / "entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    # Write exactly the validated line, so the file's character count is
    # the line's count with no trailing newline added on top.
    path.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
