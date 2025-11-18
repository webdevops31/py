#14 sum of digits of an integer until it becomes a single digit.
def sum():
    n = input("Enter a number: ")

    while len(n) > 1:
        sm = 0
        for i in n:
            sm =sm+int(i)
        print("Sum of digits:", sm)
        n = str(sm)

    print("Final sum:",n)
          
sum()
