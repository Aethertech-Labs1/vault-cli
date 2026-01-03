from cryptography.fernet import Fernet
import base64
import hashlib

def derive_key(master_password: str) -> bytes:
    digest = hashlib.sha256(master_password.encode()).digest()
    return base64.urlsafe_b64encode(digest)

def encrypt(data: bytes, master_password: str) -> bytes:
    key = derive_key(master_password)
    f = Fernet(key)
    return f.encrypt(data)

def decrypt(token: bytes, master_password: str) -> bytes:
    key = derive_key(master_password)
    f = Fernet(key)
    return f.decrypt(token)
