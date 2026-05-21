# Caesar Cipher Program
# Encrypts and decrypts messages by shifting letters

def encrypt(message, shift):
    """Encrypt a message using the Caesar Cipher technique."""
    encrypted = ""
    for char in message:
        if char.isalpha():
            # Determine the base ASCII value (uppercase or lowercase)
            base = ord('A') if char.isupper() else ord('a')
            # Shift the character and wrap around using modulo 26
            encrypted += chr((ord(char) - base + shift) % 26 + base)
        else:
            # Preserve spaces and non-letter characters
            encrypted += char
    return encrypted

def decrypt(message, shift):
    """Decrypt a message by reversing the shift."""
    # Decrypting is just encrypting with the opposite shift
    return encrypt(message, -shift)

def run_cipher():
    """Main program to handle user interaction."""
    print("=" * 35)
    print("      Caesar Cipher Program")
    print("=" * 35)

    while True:
        print("\n1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")

        choice = input("\nSelect option (1/2/3): ").strip()

        if choice == "1":
            message = input("Enter message: ")
            shift = int(input("Enter shift value: "))
            result = encrypt(message, shift)
            print(f"Encrypted message: {result}")

        elif choice == "2":
            message = input("Enter encrypted message: ")
            shift = int(input("Enter shift value used: "))
            result = decrypt(message, shift)
            print(f"Decrypted message: {result}")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, or 3.")

# Run the program
run_cipher()
