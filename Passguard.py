import getpass
import string


def check_length(pw):
    return len(pw) >= 12


def check_lowercase(pw):
    return any(c.islower() for c in pw)


def check_uppercase(pw):
    return any(c.isupper() for c in pw)


def check_digits(pw):
    return any(c.isdigit() for c in pw)


def check_symbols(pw):
    return any(c in string.punctuation for c in pw)


def check_password(pw):
    checks = {
        "Length (12+ characters)": check_length(pw),
        "Lowercase letters": check_lowercase(pw),
        "Uppercase letters": check_uppercase(pw),
        "Numbers": check_digits(pw),
        "Special symbols": check_symbols(pw)
    }

    score = sum(checks.values())

    if score <= 2:
        strength = "Weak"
    elif score <= 3:
        strength = "Medium"
    else:
        strength = "Strong"

    print("\n===== PASSGUARD REPORT =====")
    print(f"Strength: {strength}")
    print(f"Score: {score}/5")

    print("\nSuggestions:")

    for rule, passed in checks.items():
        if not passed:
            print(f"- Improve: {rule}")

    if score == 5:
        print("Excellent! All password strength rules passed.")


print("================================")
print("   PASSGUARD PASSWORD CHECKER")
print("================================")

password = getpass.getpass("Enter a sample password: ")

check_password(password)