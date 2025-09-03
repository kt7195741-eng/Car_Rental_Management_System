def authenticate_user():
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username == "admin" and password == "1234":
        print("Authentication successful!")
        return True
    else:
        print("Authentication failed!")
        return False