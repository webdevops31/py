#24 Merge two sorted lists
l1 = [1, 3, 5, 7]
l2 = [2, 4, 6, 8]
i = 0
j = 0
result = []

while i < len(l1) and j < len(l2):
    if l1[i] < l2[j]:
        result.append(l1[i])
        i += 1
    else:
        result.append(l2[j])
        j += 1

# Add remaining elements
while i < len(l1):
    result.append(l1[i])
    i += 1

while j < len(l2):
    result.append(l2[j])
    j += 1

print("Merged sorted list:", result)
