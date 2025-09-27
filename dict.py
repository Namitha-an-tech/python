dict_={"panemnamitha@gmail.com":123,"panemnaveen4@gmail.com":789,"dasarisrikanth@gmail.com":456}
user_=input("Enter the username:")
if dict_.get(user_)==None:
    print("user to login or signup")
else:
    print("The user exists")    