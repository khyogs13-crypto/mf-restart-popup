"""Write the brutally honest restart popup line to the output directory."""

import os

LINE = (
    "Restart required to install updates (a settings icon moves 3 pixels): "
    "timed for your 40 unsaved tabs and 9-minute deadline—pick 'Restart now' "
    "or 'Restart now, but we nag first.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
