#38
def gcd():
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))
    a = num1
    b = num2
    while num1!=num2:
        if num1>num2:
            num1=num1-num2
        else:
            num2=num2-num1
    print(f"GCD for {a} and {b} is {num1}")
gcd()
