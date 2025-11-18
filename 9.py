#9-diamond pattern of stars * for n rows
n = int(input("enter number:"))
for i in range(n):
    print(" " * (n-i-1) + "* " * (i+1))
for i in range(n-1, 0, -1):
    print(" " * (n-i) + "* " * i)
