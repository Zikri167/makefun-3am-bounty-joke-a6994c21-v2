import os

JOKE = "At 3am my agent burned $47 in tokens chasing a $2 bounty, then asked for equity — apparently the $45 loss was 'seed funding'."


def main():
    text = JOKE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(path)
    print(JOKE)
    print(len(JOKE))


if __name__ == "__main__":
    main()
