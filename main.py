"""Write one funny backup-plan sentence for a total Wi-Fi outage."""

import re
from pathlib import Path

SENTENCE = (
    "If the Wi-Fi dies for good, I'll mail the group chat a printed "
    "screenshot of three little typing dots, so everyone still feels "
    "ignored, just three days later and with postage."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"
FORBIDDEN = re.compile(r"https?://|www\.|@|\b\w+\.(?:txt|py|md|json)\b", re.I)


def validate(sentence: str) -> str:
    """Return the trimmed sentence, or raise if it breaks the gate."""
    text = " ".join(sentence.split())
    if not 1 <= len(text) <= 240:
        raise ValueError(f"sentence must be 1-240 characters, got {len(text)}")
    if FORBIDDEN.search(text):
        raise ValueError("sentence must not contain links, accounts, or file names")
    if text[-1] not in ".!?":
        raise ValueError("sentence must end with terminal punctuation")
    return text


def main() -> None:
    text = validate(SENTENCE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
