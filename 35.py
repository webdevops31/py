#35 dictionary for student
students = {}
n = int(input("How many students: "))
for _ in range(n):
    name = input("Enter name: ")
    phy = int(input("Enter Physics marks: "))
    chem = int(input("Enter Chemistry marks: "))
    math = int(input("Enter Math marks: "))
    total = phy + chem + math  

    students[name] = {
        "Physics": phy,
        "Chemistry": chem,
        "Math": math,
        "Score": total           
    }

print("\nName        Physics   Chemistry   Math   Score")
for name, marks in students.items():
    print(name, end='        ')
    print(marks["Physics"], end='         ')
    print(marks["Chemistry"], end='          ')
    print(marks["Math"], end='        ')
    print(marks["Score"])
