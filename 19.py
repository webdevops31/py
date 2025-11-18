#19 Replace all vowels
n = input("Enter a string: ")
v = "AEIOUaeiou"
result = ""

for char in n:
    if char in v:
        result = result + "*"
    else:
        result =result + char

print("Output:", result)
