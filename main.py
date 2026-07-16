def int_to_roman(number: int) -> str:
    """Convert an integer between 1 and 3999 into a Roman numeral."""
    if not 1 <= number <= 3999:
        raise ValueError("Number must be between 1 and 3999")

    values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    numerals = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]

    result = []
    for value, numeral in zip(values, numerals):
        count, number = divmod(number, value)
        result.append(numeral * count)

    return "".join(result)


def main() -> None:
    print("Integer to Roman Numeral Converter")
    print("Enter a number between 1 and 3999, or type 'q' to quit.\n")

    while True:
        user_input = input("Enter an integer: ").strip()

        if user_input.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            break

        try:
            number = int(user_input)
            print(f"Roman numeral: {int_to_roman(number)}\n")
        except ValueError as error:
            print(f"Invalid input: {error}\n")


if __name__ == "__main__":
    main()
