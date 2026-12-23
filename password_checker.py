"""Password Strength Checker

A small command line tool that rates a password and gives tips to improve it.
"""

import re

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123",
    "password1", "iloveyou", "admin", "welcome", "letmein",
}

# Index = score, so LABELS[5] is "Strong"
LABELS = ("Very Weak", "Very Weak", "Weak", "Fair", "Good", "Strong", "Very Strong")

# (pattern to look for, tip to show if it is missing)
VARIETY_RULES = (
    (re.compile(r"[a-z]"), "Add lowercase letters."),
    (re.compile(r"[A-Z]"), "Add uppercase letters."),
    (re.compile(r"\d"), "Add numbers."),
    (re.compile(r"[^A-Za-z0-9]"), "Add special characters like ! @ # $."),
)

# The same character three or more times in a row
REPEATED = re.compile(r"(.)\1{2}")


def has_sequence(password, length=3):
    """Return True if the password has a run like 'abc' or '123'."""
    run = 0
    previous = None
    for char in password.lower():
        if not char.isalnum():
            run = 0
        elif run and ord(char) - ord(previous) == 1:
            run += 1
        else:
            run = 1
        if run >= length:
            return True
        previous = char
    return False


def check_password(password):
    """Return (score, label, feedback) for the given password.

    score is from 0 to 6, label is a word, feedback is a list of tips.
    """
    if password.lower() in COMMON_PASSWORDS:
        return 0, LABELS[0], ["This is a very common password. Choose something unique."]

    feedback = []
    score = 0

    # Length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12 or more is better).")

    # Character variety
    for pattern, tip in VARIETY_RULES:
        if pattern.search(password):
            score += 1
        else:
            feedback.append(tip)

    # Penalties
    if REPEATED.search(password):
        score -= 1
        feedback.append("Avoid repeating the same character (like 'aaa').")
    if has_sequence(password):
        score -= 1
        feedback.append("Avoid simple sequences like 'abc' or '123'.")

    score = max(0, score)
    return score, LABELS[score], feedback


def main():
    print("=== Password Strength Checker ===")
    password = input("Enter a password: ")
    score, label, feedback = check_password(password)

    print(f"\nStrength: {label} ({score}/6)")
    if feedback:
        print("Tips:")
        for tip in feedback:
            print(f"  - {tip}")
    else:
        print("Nice! No suggestions.")


if __name__ == "__main__":
    main()
