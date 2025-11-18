#5-Armstrong
n=int(input("enter number: "))
sm=0
cpy=n
l=0
while n>0:
  n=n//10
  l=l+1
n=cpy
while n>0:
  r=n%10
  pw=1
  for i in range(1,l+1):
    pw=pw*r
  sm=sm+pw
  n=n//10
print(sm)
if sm==cpy:
  print("Armstrong number")
else:
  print("not Armstrong number")