import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encrypt_message(plaintext: str, key: bytes) -> tuple[bytes, bytes]:
    # Generate a random 12-byte nonce (never reuse a nonce with the same key)
    nonce = os.urandom(12)
    aesgcm = AESGCM(key)
    ciphertext = aesgcm.encrypt(nonce, plaintext.encode('utf-8'), None)
    return nonce, ciphertext

def decrypt_message(nonce: bytes, ciphertext: bytes, key: bytes) -> str:
    aesgcm = AESGCM(key)
    decrypted_bytes = aesgcm.decrypt(nonce, ciphertext, None)
    return decrypted_bytes.decode('utf-8')

if __name__ == "__main__":
    # Generate a secure 256-bit (32-byte) AES key
    secret_key = AESGCM.generate_key(bit_length=256)
    message = "Sensitive data to protect"

    # Encrypt
    nonce, encrypted_data = encrypt_message(message, secret_key)
    print(f"Encrypted (hex): {encrypted_data.hex()}")

    # Decrypt
    original_message = decrypt_message(nonce, encrypted_data, secret_key)
    print(f"Decrypted: {original_message}")
