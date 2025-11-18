#29 disjoint
# Input first list
list1 = []
n1 = int(input("How many elements in the first list? "))
for i in range(n1):
    element = int(input("Enter element: "))
    list1.append(element)

# Input second list
list2 = []
n2 = int(input("How many elements in the second list? "))
for i in range(n2):
    element = int(input("Enter element: "))
    list2.append(element)

# Check if lists are disjoint
disjoint = True
for i in list1:
    if i in list2:
        disjoint = False
        break

# Print result
if disjoint:
    print("The lists are disjoint (no common elements).")
else:
    print("The lists are not disjoint (they have common elements).")