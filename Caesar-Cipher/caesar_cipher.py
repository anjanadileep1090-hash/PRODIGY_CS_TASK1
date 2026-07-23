
def encrypt(text, shift):
    encrypted = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                position = ord(char) - ord('A')
                new_position = (position + shift) % 26
                encrypted += chr(new_position + ord('A'))
            else:
                position = ord(char) - ord('a')
                new_position = (position + shift) % 26
                encrypted += chr(new_position + ord('a'))
        else:
            encrypted += char

    return encrypted


def decrypt(text, shift):
    decrypted = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                position = ord(char) - ord('A')
                new_position = (position - shift) % 26
                decrypted += chr(new_position + ord('A'))
            else:
                position = ord(char) - ord('a')
                new_position = (position - shift) % 26
                decrypted += chr(new_position + ord('a'))
        else:
            decrypted += char

    return decrypted


def main():
    while True:
        print("\n===== Caesar Cipher =====")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            message = input("Enter the message: ")
            shift = int(input("Enter the shift value: "))

            encrypted_message = encrypt(message, shift)
            print("\nEncrypted Message:", encrypted_message)

        elif choice == "2":
            message = input("Enter the encrypted message: ")
            shift = int(input("Enter the shift value: "))

            decrypted_message = decrypt(message, shift)
            print("\nDecrypted Message:", decrypted_message)

        elif choice == "3":
            print("Thank you for using Caesar Cipher!")
            break

        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()