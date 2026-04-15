stored_username = "admin"
stored_password = "Admin@123"
username = input("Enter username: ")
password = input("Enter password: ")
if username == stored_username:
    if password == stored_password:
        print("Login Successful! Welcome,", username)
    else:
        print("Incorrect Password. Access Denied.")
else:
    print("Invalid Username. Access Denied.")