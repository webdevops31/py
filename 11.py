#11-LCM
a=int(input("enter a: "))
b=int(input("enter b: "))
mul=a*b
while a!=b:
  if a>b:
    a=a-b
  else:
    b=b-a
lcm=mul/a
print(f"gcd=  {a}")
print(f"lcm=  {lcm}")
