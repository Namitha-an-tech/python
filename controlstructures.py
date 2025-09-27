a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
c=("Enter the operation(add/sub/mul/div):")
if c=="add":
    print("Result",a+b)
elif c=="sub":
    print("Result",a-b)
elif c=="mul":
    print("Result",a*b)
elif c=="div":
    print("Result",a/b)
else:
    print("Invalid operation")                