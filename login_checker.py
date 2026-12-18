import os
from getpass import getpass

print("===== CYBER SECURITY LOGIN CHECKER =====")

username = input("Enter username: ")
password = getpass("Enter practice password: ")

expected_password = os.getenv("DEMO_PASSWORD")

if not expected_password:
    print("Demo password is not configured.")
elif username == "student" and password == expected_password:
    print("Login Successful!")
elif username == "student":
    print("Incorrect Password!")
else:
    print("Username Not Found!")

print("Note: Educational demonstration only.")
