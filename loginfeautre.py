# Dummy login system

username = input("Enter username: ")
password = input("Enter password: ")

# Dummy credentials
stored_username = "admin"
stored_password = "1234"

if username == stored_username and password == stored_password:
    print("Login Successful")
else:
    print("Invalid Username or Password")