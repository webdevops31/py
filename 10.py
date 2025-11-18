#10 fibbonacce
limit = int(input("Enter the number of terms: "))
a, b = 0, 1
print(f"{a} {b}",end=' ')
i=1
while i<limit-1:
  fib=a+b
  print(f"{fib}",end=' ')
  a=b
  b=fib
  i=i+1
