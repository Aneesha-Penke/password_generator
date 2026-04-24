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

def calc_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 15
    if len(password) >= 12:
        score += 15
    if len(password) >= 16:
        score += 10

    if any(c in string.ascii_lowercase for c in password):
        score += 15
    if any(c in string.ascii_uppercase for c in password):
        score += 15
    if any(c in string.digits for c in password):
        score += 15
    if any(c in SYMBOLS for c in password):
        score += 15

    # Penalty for repeating characters
    for i in range(len(password) - 2):
        if password[i] == password[i+1] == password[i+2]:
            score -= 10
            feedback.append("Avoid repeated chars")
            break

    # Penalty for sequential chars
    for i in range(len(password) - 2):
        if ord(password[i+1]) - ord(password[i]) == 1 and ord(password[i+2]) - ord(password[i+1]) == 1:
            score -= 10
            feedback.append("Avoid sequences")
            break

    score = max(0, min(100, score))

    if score < 40:
        label = "Weak"
    elif score < 60:
        label = "Fair"
    elif score < 80:
        label = "Good"
    else:
        label = "Strong"

    return score, label, feedback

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

    score, label, feedback = calc_strength(password)
    print(f"Strength: {score}/100 - {label}")
    if feedback:
        print(f"  Tip: {feedback[0]}")

    try:
        pyperclip.copy(password)
        print("Copied to clipboard!")
    except Exception:
        pass

if __name__ == "__main__":
    main()