#32 dictionary from two lists
# Input number of elements
n = int(input("How many elements do you want in the dictionary? "))
# Create empty dictionary
my_dict = {}
# Input keys and values and add to dictionary
for i in range(n):
    key = input("Enter key: ")
    value = input("Enter value: ")
    my_dict[key] = value
# Print dictionary
print("Dictionary:", my_dict)
