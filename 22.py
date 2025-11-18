#22 list and remove all even numbers
# Input the number of elements in the list
n = int(input("How many numbers do you want to enter? "))
# Initialize an empty list
lst = []

# Input numbers one by one
for i in range(n):
    num = int(input(f"Enter number {i+1}: "))
    lst.append(num)

# Remove even numbers
result = []
for num in lst:
    if num % 2 != 0:   # keep only odd numbers
        result.append(num)

# Print the updated list
print("List after removing even numbers:", result)
