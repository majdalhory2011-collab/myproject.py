x=int(input("enter your first number"))
z=input("enter the operation(+,-,/,*)")
y=int(input("enter your second number"))

if z=="+":
    print("answer=",x+y)
elif z=="-":
    print("answer=",x-y)
elif z=="*":
    print("answer=",x*y)
elif z=="/":
    print("answer=",x/y)
else:
    print("invalid operation")