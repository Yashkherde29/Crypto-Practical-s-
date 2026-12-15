
def caesar_encrypt (plain_text, key) :
    cipher_text = ""

    for char in plain_text:
        # Encrypt uppercase letters
        if char.isupper() :
            # Shift character, wrap around using % 26, and convert back to character
            cipher_text += chr((ord(char) - ord('A') + key) % 26 + ord('A'))
        # Encrypt lowercase letters
        elif char.islower() :
            cipher_text += chr((ord(char) - ord('a') + key) % 26 + ord('a'))
        # Leave spaces and punctuation exactly as they are
        else:
            cipher_text += char

    return cipher_text

def caesar_decrypt (cipher_text, key) :
    # Decryption is just shifting backwards, which means subtracting the key
    return caesar_encrypt (cipher_text, -key)

# --- Example Usage ---
message = "Yash Kherde "
shift_key = 4

# 1. Encrypt the message
encrypted = caesar_encrypt (message, shift_key)
print(f"Original: {message}")
print (f"Encrypted: {encrypted}")

# 2. Decrypt it back
decrypted = caesar_decrypt (encrypted, shift_key)
print (f"Decrypted: {decrypted}")
