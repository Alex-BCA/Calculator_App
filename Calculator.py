print("--Calculator--")
def add():
    a= float(input("Enter a first number:"))
    b= float(input("Enter a second number:"))
    print("Result =",a+b)
def sub():
    a= float(input("Enter a first number:"))
    b= float(input("Enter a second number:"))
    print("Result =",a-b)
def mul():
    a= float(input("Enter a first number:"))
    b= float(input("Enter a second number:"))
    print("Result =",a*b)
def div():
    a= float(input("Enter a first number:"))
    b= float(input("Enter a second number:"))
    if b!=0:
        print("Result =",a/b)
    else:
        print("cannot divide by zero!")
while True:
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Exit")
    choice=input("Enter yoyr choice:")
    if choice=="1":
        add()
    elif choice=="2":
        sub()
    elif choice=="3":
        mul()
    elif choice=="4":
        div()
    elif choice=="5":
        print("Exit")
        break
    else:
        print("In-valid choice")
