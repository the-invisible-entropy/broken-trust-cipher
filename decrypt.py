#!/usr/bin/env python3
"""
Decrypt Vigenère cipher.
Usage: python decrypt.py <key>
"""

import sys

def vigenere_decrypt(ciphertext, key):
    """Decrypt text using Vigenère cipher."""
    key = key.upper()
    plaintext = []
    key_index = 0
    
    for char in ciphertext:
        if char.isalpha():
            # Get the shift amount from the key
            shift = ord(key[key_index % len(key)]) - ord('A')
            
            # Decrypt the character
            if char.isupper():
                decrypted_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            else:
                decrypted_char = chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
            
            plaintext.append(decrypted_char)
            key_index += 1
        else:
            plaintext.append(char)
    
    return ''.join(plaintext)

def main():
    print("⧖ Vigenère Cipher Decoder\n")
    
    if len(sys.argv) < 2:
        print("Usage: python decrypt.py <key>")
        print("\nThe key is hidden in the git commit history.")
        print("Use: git log --oneline --all")
        print("\n⧖")
        return
    
    key = sys.argv[1]
    
    try:
        with open('encrypted.txt', 'r') as f:
            ciphertext = f.read().strip()
        
        print(f"Key: {key}")
        print(f"Ciphertext length: {len(ciphertext)} characters")
        print("\n" + "="*50)
        print("Decrypting...")
        print("="*50 + "\n")
        
        plaintext = vigenere_decrypt(ciphertext, key)
        print(plaintext)
        
        print("\n⧖")
        
    except FileNotFoundError:
        print("✗ Error: encrypted.txt not found")
        print("⧖")
    except Exception as e:
        print(f"✗ Error: {e}")
        print("⧖")

if __name__ == "__main__":
    main()
