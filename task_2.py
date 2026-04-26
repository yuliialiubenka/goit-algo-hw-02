"""Task 2: palindrome checker using collections.deque."""

from collections import deque


def is_palindrome(text: str) -> bool:
    """Return True if text is a palindrome (ignores case and spaces)."""

    # Normalize text so comparison is case-insensitive and ignores spaces.
    normalized = "".join(char.lower() for char in text if not char.isspace())
    # deque lets us compare characters from both ends.
    chars = deque(normalized)

    # Compare the first and last characters until the middle is reached.
    while len(chars) > 1:
        if chars.popleft() != chars.pop():
            return False
    return True


def main() -> None:
    """Run interactive CLI checks for palindrome strings."""

    examples = [
        "A man a plan a canal Panama",
        "Never odd or even",
        "Python",
        "Козак з казок",
    ]

    print("Examples:")

    for value in examples:
        print(f"- {value!r} -> {is_palindrome(value)}")

    print("\nEnter your own text to check.")
    print("Type 'exit' or press Ctrl+C to stop.\n")

    try:
        # Keep asking for input until the user explicitly exits.
        while True:
            user_text = input("> ").strip()

            if user_text.lower() == "exit":
                print("Goodbye.")

                break

            print(f"Palindrome: {is_palindrome(user_text)}")
    except KeyboardInterrupt:
        print("\nGoodbye.")


if __name__ == "__main__":
    main()
