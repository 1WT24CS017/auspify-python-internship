import random
import string

LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*()-_=+"


def generate_password(length, use_upper=True, use_digits=True, use_symbols=True):
    pool = LOWER
    if use_upper:
        pool += UPPER
    if use_digits:
        pool += DIGITS
    if use_symbols:
        pool += SYMBOLS

    if length < 1:
        raise ValueError("Password length must be at least 1.")

    return "".join(random.choice(pool) for _ in range(length))


def get_yes_no(prompt):
    while True:
        choice = input(f"{prompt} (y/n): ").strip().lower()
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False
        print("Please enter 'y' or 'n'.")


def main():
    print("=== Password Generator ===")
    while True:
        try:
            length = int(input("Enter password length: "))
            if length < 4:
                print("Please enter a length of at least 4 for stronger passwords.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    use_upper = get_yes_no("Include uppercase letters?")
    use_digits = get_yes_no("Include numbers?")
    use_symbols = get_yes_no("Include symbols?")

    while True:
        try:
            count = int(input("How many passwords do you want to generate? "))
            if count < 1:
                print("Please enter at least 1.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    print("\nGenerated Passwords:")
    for i in range(1, count + 1):
        pwd = generate_password(length, use_upper, use_digits, use_symbols)
        print(f"{i}. {pwd}")


if __name__ == "__main__":
    main()