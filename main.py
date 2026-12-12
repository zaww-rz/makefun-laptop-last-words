"""Entry for the funniest one-line thing your laptop would say.

Dying-laptop last words: save the file, and a parting shot at
the charger about outlasting the owner's last relationship.
"""

import os

# Revision note: two jokes in one line — the heroic "save the file"
# opener, then the relationship jab as the closing sting.
ENTRY = (
    "Save the file, not me — and tell my charger I waited longer "
    "than your last relationship."
)


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
