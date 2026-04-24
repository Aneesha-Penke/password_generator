import random
import string
import pyperclip

UPPERCASE = string.ascii_uppercase
LOWERCASE = string.ascii_lowercase
NUMBERS = string.digits
SYMBOLS = "!@#$%^&*()_+-=[]{}|;:,.<>?"

def generate_password(length, use_upper, use_lower, use_numbers, use_symbols):
    charset = ""
    required = []

    if use_upper:
        charset += UPPERCASE
        required.append(random.choice(UPPERCASE))
    if use_lower:
        charset += LOWERCASE
        required.append(random.choice(LOWERCASE))
    if use_numbers:
        charset += NUMBERS
        required.append(random.choice(NUMBERS))
    if use_symbols:
        charset += SYMBOLS
        required.append(random.choice(SYMBOLS))

    if not charset:
        return None

    password = [random.choice(charset) for _ in range(length - len(required))]
    password.extend(required)
    random.shuffle(password)
    return "".join(password)

def main():
    print("=== Password Generator ===\n")

    try:
        length = int(input("Password length (4-64): ") or 12)
        length = max(4, min(64, length))
    except ValueError:
        length = 12

    print("\nInclude character types (y/n):")
    use_upper = input("  Uppercase (A-Z)? ").lower().startswith('y')
    use_lower = input("  Lowercase (a-z)? ").lower().startswith('y')
    use_numbers = input("  Numbers (0-9)? ").lower().startswith('y')
    use_symbols = input("  Symbols (!@#$%)? ").lower().startswith('y')

    print()

    if not (use_upper or use_lower or use_numbers or use_symbols):
        print("Error: Select at least one character type.")
        return

    password = generate_password(length, use_upper, use_lower, use_numbers, use_symbols)
    print(f"Password: {password}")

    try:
        pyperclip.copy(password)
        print("Copied to clipboard!")
    except Exception:
        pass

if __name__ == "__main__":
    main()