"""Write one funny backup-plan sentence for a total Wi-Fi outage."""

import os

SENTENCE = (
    "If the Wi-Fi dies for good, I'll mail the group chat a printed "
    "screenshot of three little typing dots, so everyone still feels "
    "ignored, just three days later and with postage."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
