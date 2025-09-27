password_="Namithap#3"
if len(password_)<8:
    print("Password must contain min 8 characters")
elif password_.isdigit():
    print("Password must contain Alphabets")
elif password_.isalpha():
    print("Password must contain Numbers")
elif password_.count("@")==0 and password_.count("#")==0 and password_.count("$")==0 and password_.count("_")==0:
    print("Password must contain special characters")
elif password_.count(" ")>0:
    print("Password cannot have spaces")
else:
    print("Password is valid!")        