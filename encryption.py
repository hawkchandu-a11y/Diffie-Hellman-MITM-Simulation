
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encrypt_message(shared_key, message):
    aes = AESGCM(shared_key)
    nonce = os.urandom(12)

    ciphertext = aes.encrypt(
        nonce,
        message.encode(),
        None
    )

    return nonce, ciphertext

def decrypt_message(shared_key, nonce, ciphertext):
    aes = AESGCM(shared_key)

    plaintext = aes.decrypt(
        nonce,
        ciphertext,
        None
    )

    return plaintext.decode()


if __name__ == "__main__":
    key = AESGCM.generate_key(bit_length=256)

    message = "Hello Bob! This is a secure message."

    nonce, encrypted = encrypt_message(key, message)

    print("Original Message:", message)
    print("Encrypted Data:", encrypted.hex())

    decrypted = decrypt_message(key, nonce, encrypted)

    print("Decrypted Message:", decrypted)
