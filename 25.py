#25 Find the second largest
# input the number of elements
n = int(input("Enter number of elements: "))

# input the first two numbers
print("Enter number 1:")
num1 = int(input())
print("Enter number 2:")
num2 = int(input())

# initialize largest and second largest
if num1 > num2:
    largest = num1
    second_largest = num2
else:
    largest = num2
    second_largest = num1

# input the rest of the numbers one by one
for i in range(3, n+1):
    print(f"Enter number {i}:")
    num = int(input())
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest=num

print("Second largest number:", second_largest)