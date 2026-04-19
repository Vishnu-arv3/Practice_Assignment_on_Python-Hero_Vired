import re

def check_password_strength(password):
    """
    Checks whether the password meets security criteria.
    Returns True if strong, False otherwise.
    """

    # Minimum length check
    if len(password) < 8:
        return False

    # Uppercase & lowercase check
    if not re.search(r"[A-Z]", password) or not re.search(r"[a-z]", password):
        return False

    # Digit check
    if not re.search(r"[0-9]", password):
        return False

    # Special character check
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False

    return True


# Main script
if __name__ == "__main__":
    password = input("Enter your password: ")

    if check_password_strength(password):
        print("✅ Strong Password")
    else:
        print("❌ Weak Password")
        print("Password must:")
        print("- Be at least 8 characters long")
        print("- Include uppercase & lowercase letters")
        print("- Include at least one digit")
        print("- Include at least one special character")