import os

LINE = 'Update: the squirrel filed a restraining order, the mailman survived, and I ate your left shoe — the right one is hostage until walkies.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
