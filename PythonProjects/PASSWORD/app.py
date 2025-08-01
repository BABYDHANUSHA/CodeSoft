import random
import string

def generate_password(length):
    # Define possible characters: letters, digits, punctuation
    characters = string.ascii_letters + string.digits + string.punctuation
    # Randomly select characters and join them to create the password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    try:
        length = int(input("Enter the desired password length: "))
        if length < 1:
            print("Password length must be at least 1.")
        else:
            password = generate_password(length)
            print("🔐 Your generated password is:", password)
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    main()
