# 🔐 PassGuard – Password Strength Checker

## Project Overview
PassGuard is a Python-based command-line application that evaluates password strength and provides suggestions to improve password security.

## Features
- Checks password length (12+ characters).
- Detects lowercase letters.
- Detects uppercase letters.
- Checks numeric digits.
- Detects special symbols.
- Classifies passwords as Weak, Medium, or Strong.
- Provides improvement suggestions.
- Uses getpass to hide password input.

## Technologies Used
- Python
- getpass module
- string module

## How to Run

1. Install Python.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run:

```bash
python Passguard.py
```

5. Enter a sample password to check its strength.

## Sample Testing

| Password Type | Expected Result |
|---|---|
| abc123 | Weak |
| SecureDemo@2026 | Strong |

## Security & Ethical Note
- Never use real personal passwords for testing.
- Passwords are not printed or intentionally stored by this program.
- Test only systems and accounts you own or have permission to assess.

## Author
Dinesh Karthick R

B.E. Computer Science Engineering