import os

LINE = "I wasn't stuck in traffic; I was stuck in the shower, re-litigating an embarrassing moment from 2014."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
