#26 Separate positive and negative list
nums = [10, -5, 0, 7, -3, 12, -1]

positives = []
negatives = []

for n in nums:
    if n > 0:
        positives.append(n)
    elif n < 0:
        negatives.append(n)

print("Positive numbers:", positives)
print("Negative numbers:", negatives)