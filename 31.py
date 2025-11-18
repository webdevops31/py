#31 common in at least two
A = {1, 2, 3, 4, 9}
B = {3, 4, 5, 6}
C = {4, 6, 7, 3}
# step 1: common in A and B
ab = A.intersection(B)
# step 2: common in B and C
bc = B.intersection(C)
# step 3: common in A and C
ac = A.intersection(C)
# step 4: combine all
result = ab.union(bc).union(ac)
print("Elements common in at least two sets:", result)
