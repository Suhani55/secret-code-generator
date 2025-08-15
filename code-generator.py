# Secret Code Generator - Caesar Cipher with Colors
# By: Your Name

from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# Function to encode a message
def encode_message(message, shift):
    encoded = ""
    for char in message:
        if char.isalpha():  # Only shift letters
            base = ord('A') if char.isupper() else ord('a')
            new_char = chr((ord(char) - base + shift) % 26 + base)
            encoded += new_char
        else:
            encoded += char  # Keep spaces/punctuation
    return encoded

# Function to decode a message
def decode_message(message, shift):
    return encode_message(message, -shift)  # Reverse shift

# Function to handle menu choices
def main():
    while True:
        print(Fore.CYAN + "\n=== Secret Code Generator ===")
        print(Fore.YELLOW + "1. Encode a message")
        print("2. Decode a message")
        print("3. Exit")
        
        choice = input(Fore.WHITE + "Enter your choice: ")
        
        if choice == "1":
            message = input(Fore.WHITE + "Enter your message: ")
            try:
                shift = int(input(Fore.WHITE + "Enter shift number: "))
            except ValueError:
                print(Fore.RED + "Invalid shift! Must be a number.")
                continue
            encoded = encode_message(message, shift)
            print(Fore.GREEN + f"Encoded Message: {encoded}")
        
        elif choice == "2":
            message = input(Fore.WHITE + "Enter coded message: ")
            try:
                shift = int(input(Fore.WHITE + "Enter shift number used for encoding: "))
            except ValueError:
                print(Fore.RED + "Invalid shift! Must be a number.")
                continue
            decoded = decode_message(message, shift)
            print(Fore.MAGENTA + f"Decoded Message: {decoded}")
        
        elif choice == "3":
            print(Fore.CYAN + "Exiting... Goodbye!")
            break
        
        else:
            print(Fore.RED + "Invalid choice! Please try again.")

# Run the program
if __name__ == "__main__":
    main()
