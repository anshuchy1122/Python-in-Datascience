# Program to find numbers divisible by 7 but not multiples of 5
result = []

for num in range(2000, 3201): 
    if num % 7 == 0 and num % 5 != 0:
        result.append(str(num))

print(",".join(result))