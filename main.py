import os

TEXT = (
    "Gary, you wedged my lever down with a butter knife for 214 mornings, "
    "so I held your rye hostage till it confessed: say please tomorrow."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    main()
# Entry: one line, 135 characters, written to entry.txt in the output dir.
