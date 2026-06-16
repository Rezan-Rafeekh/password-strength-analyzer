import re
import secrets
import string


COMMON_PASSWORDS = {
    "password",
    "123456",
    "12345678",
    "qwerty",
    "abc123",
    "password123",
    "admin"
}


def check_password_strength(password):
    score = 0
    feedback = []

    if password in COMMON_PASSWORDS:
        return {
            "strength": "Very Weak",
            "score": 0,
            "feedback": ["This password is very common and easily guessed."]
        }

    # Length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    # Digits
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    # Special Characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add special characters.")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    elif score <= 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "strength": strength,
        "score": score,
        "feedback": feedback
    }


def generate_password(length=16):
    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    return ''.join(
        secrets.choice(characters)
        for _ in range(length)
    )


def main():
    print("\nPassword Strength Analyzer")
    print("-" * 30)

    while True:
        print("\n1. Check Password")
        print("2. Generate Secure Password")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            password = input("Enter password: ")

            result = check_password_strength(password)

            print(f"\nStrength: {result['strength']}")
            print(f"Score: {result['score']}")

            if result["feedback"]:
                print("\nSuggestions:")
                for item in result["feedback"]:
                    print(f"- {item}")

        elif choice == "2":
            length = int(input("Password length: "))
            print("\nGenerated Password:")
            print(generate_password(length))

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
