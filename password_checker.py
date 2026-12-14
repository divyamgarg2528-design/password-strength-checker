"""Password Strength Checker

A small command line tool that rates a password and gives tips to improve it.
Uses only the Python standard library.
"""

import getpass
import re

# A tiny sample of very common passwords. You can extend this list
# or load a bigger wordlist from a file.
COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123",
    "password1", "iloveyou", "admin", "welcome", "letmein",
}


def has_sequence(password, length=3):
    """Return True if the password has a run like 'abc' or '123'."""
    lowered = password.lower()
    for i in range(len(lowered) - length + 1):
        chunk = lowered[i:i + length]
        if all(c.isalnum() for c in chunk):
            codes = [ord(c) for c in chunk]
            if all(codes[j + 1] - codes[j] == 1 for j in range(length - 1)):
                return True
    return False


def check_password(password):
    """Return (score, label, feedback) for the given password.

    score is from 0 to 6, label is a word, feedback is a list of tips.
    """
    feedback = []
    score = 0

    if password.lower() in COMMON_PASSWORDS:
        return 0, "Very Weak", ["This is a very common password. Choose something unique."]

    # Length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12 or more is better).")

    # Character variety
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers.")
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("Add special characters like ! @ # $.")

    # Penalties
    if re.search(r"(.)\1{2,}", password):
        score -= 1
        feedback.append("Avoid repeating the same character (like 'aaa').")
    if has_sequence(password):
        score -= 1
        feedback.append("Avoid simple sequences like 'abc' or '123'.")

    score = max(0, min(score, 6))
    labels = ["Very Weak", "Very Weak", "Weak", "Fair", "Good", "Strong", "Very Strong"]
    return score, labels[score], feedback


def main():
    print("=== Password Strength Checker ===")
    password = getpass.getpass("Enter a password (input is hidden): ")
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
