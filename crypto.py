import os
import base64
from dotenv import load_dotenv
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

load_dotenv()
AES_KEY = os.getenv("NOT_MY_KEY")

if not AES_KEY:
    raise Exception("Missing NOT_MY_KEY")

AES_KEY = AES_KEY.encode()[:32]

def pad(data):
    while len(data) % 16 != 0:
        data += b' '
    return data

def encrypt_private_key(private_key):
    iv = get_random_bytes(16)
    cipher = AES.new(AES_KEY, AES.MODE_CBC, iv)
    encrypted = cipher.encrypt(pad(private_key.encode()))
    return base64.b64encode(iv + encrypted).decode()

def decrypt_private_key(encrypted_data):
    raw = base64.b64decode(encrypted_data)
    iv = raw[:16]
    encrypted = raw[16:]
    cipher = AES.new(AES_KEY, AES.MODE_CBC, iv)
    return cipher.decrypt(encrypted).decode().strip()