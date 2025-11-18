#37 perfect number
i = 1
sum = 0
n = int(input("Enter a number: "))
while i < n:
    if n % i == 0:
        sum = sum + i
    i += 1
if sum == n:
    print("perfect no")
else:
    print("not perfect no") 
