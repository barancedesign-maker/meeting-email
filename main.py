import os

JOKE = (
    "Fourteen people, one hour, zero decisions \u2014 but great news: "
    "we've scheduled a follow-up meeting to decide what the email should say."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
