import pandas as pd
import os
import hashlib

USER_FILE = "users.csv"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def init_users():
    if not os.path.exists(USER_FILE):
        df = pd.DataFrame(columns=["username", "password"])
        df.to_csv(USER_FILE, index=False)


#Register user
def register_user(username, password):
    init_users()
    df = pd.read_csv(USER_FILE)

    if username in df["username"].values:
        return False, "User already exists"

    new_user = {
        "username": username,
        "password": hash_password(password)
    }

    df.loc[len(df)] = new_user
    df.to_csv(USER_FILE, index=False)

    return True, "User created successfully"


# login user
def login_user(username, password):
    init_users()
    df = pd.read_csv(USER_FILE)

    hashed = hash_password(password)

    user_row = df[(df["username"] == username) & (df["password"] == hashed)]

    if not user_row.empty:
        return True

    return False