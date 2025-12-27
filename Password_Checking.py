def Password_checking(Password):
    has_upper=False
    has_lower=False
    has_digit=False
    has_special=False

    if len(Password) < 8:
        print("Password must be at least 8 characters")
        return
    else:
        for ch in Password:
            if ch.isupper():
                has_upper=True
            elif ch.islower():
                has_lower=True
            elif ch.isdigit():
                has_digit=True
            else:
                has_special=True
    
    if has_upper and has_lower and has_digit and has_special:
        print("Password is Strong")
    else:
        print("Password is Weak")
        if not has_upper:
            print("Missing a Uppercase")
        if not has_lower:
            print("Missing a Lowercase")
        if not has_digit:
            print("Missing a Number")
        if not has_special:
            print("Missing a Special Character")

pwd=input("Enter the Password:")
Password_checking(pwd)