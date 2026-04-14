"""
Caesar Cipher Implementation
A simple substitution cipher that shifts letters by a fixed number of positions.
"""

class CaesarCipher:
    def __init__(self):
        """Initialize the Caesar Cipher with alphabet constants."""
        self.alphabet_lower = 'abcdefghijklmnopqrstuvwxyz'
        self.alphabet_upper = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    
    def encrypt(self, message, shift):
        """
        Encrypt a message using Caesar Cipher.
        
        Args:
            message (str): The text to encrypt
            shift (int): The number of positions to shift (can be positive or negative)
        
        Returns:
            str: The encrypted message
        """
        result = []
        shift = shift % 26  # Normalize shift to 0-25 range
        
        for char in message:
            if char in self.alphabet_lower:
                # Find new position for lowercase letters
                original_pos = self.alphabet_lower.index(char)
                new_pos = (original_pos + shift) % 26
                result.append(self.alphabet_lower[new_pos])
            
            elif char in self.alphabet_upper:
                # Find new position for uppercase letters
                original_pos = self.alphabet_upper.index(char)
                new_pos = (original_pos + shift) % 26
                result.append(self.alphabet_upper[new_pos])
            
            else:
                # Keep non-alphabetic characters unchanged
                result.append(char)
        
        return ''.join(result)
    
    def decrypt(self, message, shift):
        """
        Decrypt a message using Caesar Cipher.
        
        Args:
            message (str): The text to decrypt
            shift (int): The shift value used for encryption
        
        Returns:
            str: The decrypted message
        """
        # Decryption is just encryption with negative shift
        return self.encrypt(message, -shift)
    
    def brute_force_decrypt(self, message):
        """
        Try all possible shifts to decrypt a message (for educational purposes).
        
        Args:
            message (str): The encrypted text
        
        Returns:
            dict: A dictionary with shift values and corresponding decrypted texts
        """
        results = {}
        for shift in range(26):
            decrypted = self.encrypt(message, -shift)
            results[shift] = decrypted
        return results


def main():
    """Main function to interact with the user."""
    cipher = CaesarCipher()
    
    while True:
        print("\n" + "="*50)
        print("CAESAR CIPHER PROGRAM")
        print("="*50)
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Brute force decrypt (try all shifts)")
        print("4. Exit")
        print("="*50)
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            # Encryption
            message = input("Enter the message to encrypt: ")
            while True:
                try:
                    shift = int(input("Enter the shift value (integer): "))
                    break
                except ValueError:
                    print("Invalid input. Please enter an integer.")
            
            encrypted = cipher.encrypt(message, shift)
            print(f"\nOriginal message: {message}")
            print(f"Shift value: {shift}")
            print(f"Encrypted message: {encrypted}")
        
        elif choice == '2':
            # Decryption
            message = input("Enter the message to decrypt: ")
            while True:
                try:
                    shift = int(input("Enter the shift value used for encryption: "))
                    break
                except ValueError:
                    print("Invalid input. Please enter an integer.")
            
            decrypted = cipher.decrypt(message, shift)
            print(f"\nEncrypted message: {message}")
            print(f"Shift value: {shift}")
            print(f"Decrypted message: {decrypted}")
        
        elif choice == '3':
            # Brute force decryption (educational)
            message = input("Enter the encrypted message to brute force: ")
            print("\n" + "="*50)
            print("BRUTE FORCE RESULTS")
            print("="*50)
            
            results = cipher.brute_force_decrypt(message)
            for shift, decrypted in results.items():
                print(f"Shift {shift:2d}: {decrypted}")
        
        elif choice == '4':
            # Exit
            print("\nThank you for using the Caesar Cipher program!")
            break
        
        else:
            print("\nInvalid choice. Please enter a number between 1 and 4.")
        
        # Ask if user wants to continue
        if choice != '4':
            input("\nPress Enter to continue...")


def demo():
    """Demonstrate the Caesar Cipher with examples."""
    cipher = CaesarCipher()
    
    print("="*50)
    print("CAESAR CIPHER DEMONSTRATION")
    print("="*50)
    
    # Example 1
    message1 = "Hello, World!"
    shift1 = 3
    encrypted1 = cipher.encrypt(message1, shift1)
    decrypted1 = cipher.decrypt(encrypted1, shift1)
    
    print(f"\nExample 1:")
    print(f"Original: {message1}")
    print(f"Shift: {shift1}")
    print(f"Encrypted: {encrypted1}")
    print(f"Decrypted: {decrypted1}")
    
    # Example 2
    message2 = "The quick brown fox jumps over the lazy dog"
    shift2 = 5
    encrypted2 = cipher.encrypt(message2, shift2)
    decrypted2 = cipher.decrypt(encrypted2, shift2)
    
    print(f"\nExample 2:")
    print(f"Original: {message2}")
    print(f"Shift: {shift2}")
    print(f"Encrypted: {encrypted2}")
    print(f"Decrypted: {decrypted2}")
    
    # Example 3: Negative shift
    message3 = "Python Programming"
    shift3 = -2
    encrypted3 = cipher.encrypt(message3, shift3)
    decrypted3 = cipher.decrypt(encrypted3, shift3)
    
    print(f"\nExample 3 (Negative shift):")
    print(f"Original: {message3}")
    print(f"Shift: {shift3}")
    print(f"Encrypted: {encrypted3}")
    print(f"Decrypted: {decrypted3}")
    
    # Example 4: Brute force demonstration
    encrypted4 = "Wkh txlfn eurzq ira mxpsv ryhu wkh odcb grj"
    print(f"\nExample 4 (Brute Force):")
    print(f"Encrypted: {encrypted4}")
    print("\nTrying all possible shifts...")
    
    results = cipher.brute_force_decrypt(encrypted4)
    print("Shift 3: " + results[3])  # This should be the correct one


if __name__ == "__main__":
    # Uncomment the line below to run the demo
    # demo()
    
    # Run the interactive program
    main()
