import os

JOKE = (
    "We spent an hour in a meeting to decide what to put in an email, "
    "then scheduled a follow-up meeting to approve the email."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
