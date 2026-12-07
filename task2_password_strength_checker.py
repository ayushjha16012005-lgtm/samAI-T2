"""Task 2: Password Strength Checker."""
import getpass
import string


def check_password(password):
    feedback = []
    score = 0

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")
    if len(password) >= 12:
        score += 1

    if any(c.islower() for c in password) and any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Mix uppercase and lowercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        feedback.append("Add at least one special character (e.g. @, #, !).")

    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"
    return strength, score, feedback


def main():
    print("=== Password Strength Checker ===")
    while True:
        password = getpass.getpass("\nEnter a password (hidden, blank to quit): ")
        if not password:
            print("Goodbye!")
            break
        strength, score, feedback = check_password(password)
        print(f"Strength: {strength} (score {score}/5)")
        for tip in feedback:
            print(" -", tip)


if __name__ == "__main__":
    main()
