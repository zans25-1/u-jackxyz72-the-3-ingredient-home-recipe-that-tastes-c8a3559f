import os

ENTRY = (
    "1 cabbage, 2 tbsp white miso, 50g butter: dry-char core-on wedges 4 min/side, "
    "baste in miso-butter till lacquered — black-edged, smoky-sweet, steakhouse-rich."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
