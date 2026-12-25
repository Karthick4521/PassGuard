# 🔐 PassGuard – Password Strength Checker

## Project Overview
PassGuard is a Python-based command-line application that evaluates password strength and provides suggestions to improve password security. It estimates password entropy, detects common password patterns, and checks whether a password appears in known data breaches using the Have I Been Pwned (HIBP) API.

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
- Checks known password breaches using the HIBP Range API.
- Uses k-Anonymity by sending only the first 5 characters of the SHA-1 hash.
- Handles API timeouts and connection errors.

## Technologies Used
- Python
- math module
- getpass module
- string module
- re module
- hashlib
- requests
- pytest
- unittest.mock

## Project Files
- `Passguard.py` – Main password checker.
- `breach_check.py` – HIBP breach-checking module.
- `test_passguard.py` – Automated password checker tests.
- `test_breach_check.py` – Automated breach-checking tests.
- `common.txt` – List of common passwords and words.
- `README.md` – Project documentation.

## How to Run

1. Install Python.
2. Download or clone this repository.
3. Install the required package:

```bash
python -m pip install requests
```

4. Open the project folder in VS Code.
5. Run:

```bash
python Passguard.py
```

6. Enter a sample password to check its strength.

## Automated Testing

Run all tests using:

```bash
python -m pytest -v
```

### Week 1 & Week 2 Test Results
**11 tests passed successfully.**

Tests cover:
- Password length validation.
- Lowercase and uppercase detection.
- Digit and symbol detection.
- Entropy estimation.
- Common password detection.
- Keyboard sequence detection.
- Repeated character detection.
- Year pattern detection.

### Week 3 Test Results
**5 tests passed successfully.**

Tests cover:
- Breach found detection.
- No breach found detection.
- API timeout handling.
- Connection error handling.
- Verification that only a 5-character hash prefix is sent.

## Sample Testing

| Password Type | Expected Result |
|---|---|
| abc123 | Weak |
| SecureDemo@2026 | Pattern warnings may reduce strength |

## Security & Ethical Note
- Never use real personal passwords for testing.
- Passwords are not printed or intentionally stored by this program.
- Only the first 5 characters of the SHA-1 hash are sent to the HIBP Range API.
- The remaining hash comparison happens locally.
- SHA-1 is used for the HIBP lookup protocol, not for secure password storage.
- A result of no breach found does not guarantee that a password is secure.
- Test only systems and accounts you own or have permission to assess.

## Learning Outcomes
- Improved Python programming skills.
- Learned password entropy estimation.
- Practiced common password pattern detection.
- Learned automated testing using pytest.
- Implemented API integration.
- Understood SHA-1 hashing and k-Anonymity.
- Practiced error handling and mocking API responses.
- Improved code organization and debugging skills.

## Author
**Dinesh Karthick R**

B.E. Computer Science Engineering

GitHub: [Karthick4521](https://github.com/Karthick4521)

**Internship:** SkillMe – Cybersecurity Internship
