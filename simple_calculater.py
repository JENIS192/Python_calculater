c = input('Enter your choice f"{+,-,*,/}"')
print()
x = int(input("Enter the first number : "))
print()
y = int(input("Enter the second number : "))
print()


def jen(j, p):
    a = j
    b = p
    if c == "+":
        print("Addition value is : " + str(a + b))

    elif c == "-":
        print("Substration value is : " + str(a - b))

    elif c == "*":
        print("Multipy value is : " + str(a * b))

    elif c == "/":
        print("diveded by value is : " + str(a / b))

    elif c == "+-*/":
        print
        print("Addition value is : " + str(a + b))
        print("Substration value is : " + str(a - b))
        print("Multipy value is : " + str(a * b))
        print("diveded by value is : " + str(a / b))
    else:
        print("Not Avaible")


jen(x, y)
