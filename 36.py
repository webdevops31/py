#36  function that returns the factorial of a number using recursion.
def factorial(n):
    i = 1
    fac = 1
    while i <= n:
        fac = fac * i
        i = i + 1
    return fac
n = int(input("Enter n: "))
print("Factorial:", factorial(n))
