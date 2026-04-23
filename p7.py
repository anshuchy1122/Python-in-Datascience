original = 121
num = original
rev = 0
while num > 0:
    rev = (rev*10) + (num % 10)
    num //=10
    if original == rev:
        print("palidrome")
    else:
        print("not a palidrome")