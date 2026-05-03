import uuid
from argon2 import PasswordHasher

ph = PasswordHasher()

def generate_password():
    return str(uuid.uuid4())

def hash_password(password):
    return ph.hash(password)