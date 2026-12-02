
# User Registration Signin Signup

from customer import *
from bank import Bank
import random
import re


def SignUp():

    username = input("Create Username: ")

    if not re.fullmatch(r"[A-Za-z0-9_]{3,20}", username):
        print("Invalid username")
        return

    # Check username availability
    temp = db_query(
        "SELECT username FROM customers WHERE username = %s",
        (username,)
    )

    if temp:
        print("Username Already Exists")
        return

    print("Username is Available. Please Proceed")

    password = input("Enter Your Password: ")
    name = input("Enter Your Name: ")
    age = input("Enter Your Age: ")
    city = input("Enter Your City: ")

    # Generate unique account number
    while True:
        account_number = random.randint(10000000, 99999999)

        temp = db_query(
            "SELECT account_number FROM customers WHERE account_number = %s",
            (account_number,)
        )

        if not temp:
            print("Your Account Number:", account_number)
            break

    # Create customer
    cobj = Customer(
        username,
        password,
        name,
        age,
        city,
        account_number
    )

    cobj.createuser()

    # Create bank transaction table
    bobj = Bank(username, account_number)
    bobj.create_transaction_table()

    print("Registration Successful!")


def SignIn():

    username = input("Enter Username: ")

    if not re.fullmatch(r"[A-Za-z0-9_]{3,20}", username):
        print("Invalid username")
        return

    # Check username
    temp = db_query(
        "SELECT password FROM customers WHERE username = %s",
        (username,)
    )

    if temp:

        while True:

            password = input(
                f"Welcome {username.capitalize()} Enter Password: "
            )

            if temp[0][0] == password:
                print("Sign In Successfully!")
                return username

            else:
                print("Wrong Password. Try Again")

    else:
        print("Enter Correct Username")
        return