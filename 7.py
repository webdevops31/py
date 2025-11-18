#7- character as vowel,consonant,digit,special symbol.
char = input("Enter a character: ")
num=ord(char)
if num>=97 and num <=122:
    if char in "aeiou":
        print(f"{char} is a vowel.")
    else:
        print(f"{char} is a consonant.")
elif num >=48 and num <= 57:
    print(f"{char} is a digit.")
else:
    print("Special symbol.")
