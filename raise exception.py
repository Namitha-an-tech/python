def withdraw(x):
    if x<0:
        raise ValueError("Amount should not be negative")
    else:
        return x
try:
    print("available balance:",withdraw(-2500))
except:
    print("negative balance")        