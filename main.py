import re

def check_password_strength(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter")

    # Lowercase check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter")

    # Digit check
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Include at least one number")

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character")

    return score, feedback


def get_strength(score):
    if score == 5:
        return "Strong ✅"
    elif score >= 3:
        return "Moderate ⚠"
    else:
        return "Weak ❌"


def main():
    print("=" * 50)
    print("PASSWORD COMPLEXITY CHECKER")
    print("=" * 50)

    while True:
        password = input("\nEnter your password: ")

        score, feedback = check_password_strength(password)
        strength = get_strength(score)

        print(f"\nPassword Strength: {strength}")

        if feedback:
            print("\nSuggestions to improve:")
            for item in feedback:
                print(f"- {item}")
        else:
            print("Your password is strong!")

        choice = input("\nCheck another password? (y/n): ").lower()
        if choice != 'y':
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()