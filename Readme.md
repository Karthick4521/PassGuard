# 🔐 PassGuard – Password Strength Checker

## Project Overview
PassGuard is a Python-based command-line application that evaluates password strength and provides suggestions to improve password security. It also estimates password entropy and detects common password patterns.

## Features
- Checks password length (12+ characters).
- Detects lowercase letters.
- Detects uppercase letters.
- Checks numeric digits.
- Detects special symbols.
- Classifies passwords as Weak, Medium, or Strong.
- Estimates password entropy in bits.
- Detects common password words.
- Identifies keyboard sequences.
- Detects repeated characters.
- Identifies year patterns in passwords.
- Provides improvement suggestions.
- Uses getpass to hide password input.

## Technologies Used
- Python
- math module
- getpass module
- string module
- pytest

## Project Files
- `Passguard.py` – Main password checker.
- `test_passguard.py` – Automated test cases.
- `common.txt` – List of common passwords and words.
- `README.md` – Project documentation.

## How to Run

1. Install Python.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run:

```bash
python Passguard.py
```

5. Enter a sample password to check its strength.

## Automated Testing

Run the following command:

```bash
python -m pytest -v
```

**Test Results: 11 Passed**

The automated tests cover:
- Password length validation.
- Lowercase and uppercase detection.
- Digit and symbol detection.
- Entropy estimation.
- Common password detection.
- Keyboard sequence detection.
- Repeated character detection.
- Year pattern detection.

## Sample Testing

| Password Type | Expected Result |
|---|---|
| abc123 | Weak |
| SecureDemo@2026 | Pattern warnings may reduce strength |

## Security & Ethical Note
- Never use real personal passwords for testing.
- Passwords are not printed or intentionally stored by this program.
- Test only systems and accounts you own or have permission to assess.

## Learning Outcomes
- Improved Python programming skills.
- Learned password entropy estimation.
- Practiced common password pattern detection.
- Learned automated testing using pytest.
- Improved code organization and debugging skills.

## Author
**Dinesh Karthick R**

B.E. Computer Science Engineering

GitHub: [Karthick4521](https://github.com/Karthick4521)

**Internship:** SkillMe – Cybersecurity Internship

