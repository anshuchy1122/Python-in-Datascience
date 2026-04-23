#factorial number
num1=int(input("Enter a positive number"))
factorial=1
if num1 < 0:
    print("only defined positive number")
elif num1 == 0:
    print("factorial of 0 is 1. ")
else:
    for i in range(1, num1 + 1):
        factorial *= i
print(f"factorial of {num1} is {factorial}")