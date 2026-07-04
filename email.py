email = input("Enter your email: ")

if "@" in email and "." in email:
    at = email.index("@")

    if at > 0 and "." in email[at:]:
        print("Valid Email")
    else:
        print("Invalid Email")
else:
    print("Invalid Email")