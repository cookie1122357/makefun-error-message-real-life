"""Write the one-line entry for the Funniest Error Message bounty."""

import os

ENTRY = (
    "Error 0x2F4A: laundry completed successfully, but the clean clothes "
    "have moved onto the bedroom chair and now refuse to leave."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
