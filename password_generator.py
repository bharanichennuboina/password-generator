
import random
import string

while True:

    # Ask for password length
    length = int(input("Enter password length: "))

    # Ask for character types
    upper = input("Include uppercase letters? (Y/N): ")
    numbers = input("Include numbers? (Y/N): ")
    symbols = input("Include symbols? (Y/N): ")

    # Build character pool
    characters = string.ascii_lowercase

    types = 1

    if upper.lower() == "y":
        characters += string.ascii_uppercase
        types += 1

    if numbers.lower() == "y":
        characters += string.digits
        types += 1

    if symbols.lower() == "y":
        characters += string.punctuation
        types += 1

    # Generate password
    password = ""

    for i in range(length):
        password += random.choice(characters)

    # Calculate strength
    if types == 1:
        strength = "Weak"
    elif types == 2:
        strength = "Moderate"
    else:
        strength = "Strong"

    # Display result
    print("Generated Password :", password)
    print("Strength           :", strength)

    # Ask to generate again
    again = input("Generate another password? (Y/N): ")

    if again.lower() != "y":
        print("Thank you for using Password Generator!")
        break
