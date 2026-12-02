import os

ENTRY = "Vampire, stop paying for a Florida timeshare you can only use at midnight: this sunscreen lets you use the pool at noon, or we refund you every century until it works."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
