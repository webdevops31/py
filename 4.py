#4-mixed numbers "a1b2c3"
s = input("Enter a mixed string: ")
total = 0
for i in s:
    if '0' <= i and i  <= '9':     # relational operator
        total = total + int(i)     # typecasting to int
print("Sum =", total)
