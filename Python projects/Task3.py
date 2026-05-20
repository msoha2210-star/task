import random
import string

def generate_password():
    # User Input
    length = int(input("Enter password length: "))

    # Characters to choose from
    characters = string.ascii_letters + string.digits + string.punctuation

    # Generate Password
    password = ''.join(random.choice(characters) for _ in range(length))

    # Display the Password
    print("Your generated password is:", password)

# Run the program
generate_password()