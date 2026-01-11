def caesar(text, shift, encrypt=True):
    """
    Encrypts or decrypts text using Caesar cipher.
    Args:
        text (str): The text to encrypt/decrypt
        shift (int): Number of positions to shift (1-25)
        encrypt (bool): True to encrypt, False to decrypt
    Returns: 
        str: The encrypted/decrypted text
    """
    if not isinstance(shift, int):
        raise TypeError("Shift must be an integer value.")
    if shift < 1 or shift > 25:
        raise ValueError("Shift must be an integer between 1 and 25.")
    
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    if not encrypt:
        shift = -shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    encrypted_text = text.translate(translation_table)
    return encrypted_text


def encrypt(text, shift):
    return caesar(text, shift)


def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)


if __name__ == "__main__":
    # Test encryption
    encrypted = encrypt("hello world", 3)
    print(f"Encrypted: {encrypted}")
    
    # Test decryption
    decrypted = decrypt(encrypted, 3)
    print(f"Decrypted: {decrypted}")

    # Additional tests
    print("\n--- Additional Tests ---")
    
    # Test with uppercase
    test1 = encrypt("Hello World!", 5)
    print(f"Uppercase test: {test1}")
    print(f"Decrypted: {decrypt(test1, 5)}")
    
    # Test error handling
    print("\n--- Error Handling Tests ---")
    try:
        encrypt("test", "five")
    except TypeError as e:
        print(f"TypeError caught: {e}")
    
    try:
        encrypt("test", 30)
    except ValueError as e:
        print(f"ValueError caught: {e}")