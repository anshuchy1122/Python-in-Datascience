#Count the number of digits in a number using a while loop.
num1 = 12345 
count = 0
while num1 > 0:
    num1 //= 10
    count +=1
    print("numbers: ", count)