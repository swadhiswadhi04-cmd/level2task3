import string

def check_password_strength(password):
    
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(char in string.punctuation for char in password)

    length = len(password)

    if length >= 8 and has_upper and has_lower and has_digit and has_special:
        return "Strong Password"
    
    elif length >= 6 and (has_upper or has_lower) and has_digit:
        return "Medium Password"
    
    else:
        return "Weak Password"


# Example usage
password = input("Enter your password: ")
result = check_password_strength(password)

print("Password Strength:", result)
