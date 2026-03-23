import os
from cryptography.hazmat.primitives.ciphers.aead import AESCCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


class CryptoEngine:
    def __init__(self, password: str):
        # in a real app, sa;t should be stored/retrieved from a config file
        self.salt = b'\x00' * 16
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=self.salt,
            iterations=100000,
        )
        self.key = kdf.derive(password.encode())
        self.aes = AESCCM(self.key)
        
    def encrypt(self, data: bytes) -> bytes:
        nonce = os.urandom(12)
        # returns nonce + ciphertext + auth (GCM handles integrity)
        return nonce + self.aes.encrypt(nonce, data, None)
    
    def decrypt(self, encrypted_data: bytes) -> bytes:
        nonce = encrypted_data[:12]
        ciphertext = encrypted_data[12:]
        return self.aes.decrypt(nonce, ciphertext, None)
    
    
    