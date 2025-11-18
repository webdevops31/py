#20 most(frequent)character in a string
s = input("Enter a string: ")

max_count = 0
most_frequent = ""
for ch in s:
    if s.count(ch) > max_count:
        max_count = s.count(ch)
        most_frequent = ch
print("Most frequent character:", most_frequent)

