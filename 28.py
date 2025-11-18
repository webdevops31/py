#28 count the frequency
# Input the number of elements
n = int(input("How many elements in the tuple? "))

# Input elements one by one using while loop
tup = ()
count = 0
while count < n:
    num = int(input("Enter an element: "))
    tup += (num,)
    count += 1

# Keep track of elements we have already counted
counted = []

# Count frequency
for item in tup:
    if item not in counted:
        freq = tup.count(item)
        print(item, "occurs", freq, "time(s)")
        counted.append(item)
