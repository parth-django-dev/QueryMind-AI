from cryptography.fernet import Fernet, InvalidToken
from django.conf import settings

cipher = Fernet(settings.DATABASE_ENCRYPTION_KEY.encode())

def encrypt_password(password: str) -> str:
    password_bytes = password.encode()
    encrypted_password = cipher.encrypt(password_bytes)
    decoded_password = encrypted_password.decode()
    
    return decoded_password

def decrypt_password(encrypted_password: str) -> str:
    try:
        password_bytes = encrypted_password.encode()
        decrypted_password = cipher.decrypt(password_bytes)
        decoded_password = decrypted_password.decode()
    except InvalidToken as exc:
        raise ValueError("Unable to decrypt password.") from exc
    
    return decoded_password