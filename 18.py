#18 palindrome
string = input("Enter a string: ")
s = string.replace(" ", "").lower()
rev = ""
for ch in s:
    rev = ch + rev
if s == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
