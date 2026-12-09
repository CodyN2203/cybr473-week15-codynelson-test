## This code snippet was leaked from the company website's GitHub Repository
## So we know exactly how they are hashing passwords.

import bcrypt

def hash_password(plain_password: str) -> bytes:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(plain_password.encode("utf-8"), salt)
    return hashed

def is_password_correct(plain_password: str, stored_hash: bytes) -> bool:
    return bcrypt.checkpw(plain_password.encode("utf-8"), stored_hash)

## Test Code:
if __name__ == "__main__":
    #plain_password = "mysupersecretsecurepassword123#"

    plain_password = input("Enter password to hash: ")
    hash = hash_password(plain_password)

    print(f"Hashed Password: {hash}")
    print(f"------ Now Try to Login With The Password ------ ")
    login_password = input("Enter password to login: ")
    log_user_in = is_password_correct(login_password, hash)
    if log_user_in:
        print("User can log in!")
    else:
        print("User cannot log in. Incorrect password.")


