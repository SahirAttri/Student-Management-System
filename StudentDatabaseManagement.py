def add_student():
    f = open("students.txt", "a")
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")
    f.write(roll + "," + name + "," + marks + "\n")
    f.close()
    print("Record Added")

def display_students():
    f = open("students.txt", "r")
    data = f.readlines()
    for line in data:
        roll, name, marks = line.strip().split(",")
        print(roll, name, marks)
    f.close()

def search_student():
    f = open("students.txt", "r")
    r = input("Enter Roll No to Search: ")
    found = False
    for line in f:
        roll, name, marks = line.strip().split(",")
        if roll == r:
            print("Record Found:", roll, name, marks)
            found = True
    f.close()
    if not found:
        print("Not Found")

def delete_student():
    r = input("Enter Roll No to Delete: ")
    f = open("students.txt", "r")
    data = f.readlines()
    f.close()

    f = open("students.txt", "w")
    for line in data:
        roll, name, marks = line.strip().split(",")
        if roll != r:
            f.write(line)
    f.close()
    print("Record Deleted (if existed)")

while True:
    print("\n1. Add Student")
    print("2. Display All")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    ch = input("Enter choice: ")

    if ch == "1":
        add_student()
    elif ch == "2":
        display_students()
    elif ch == "3":
        search_student()
    elif ch == "4":
        delete_student()
    elif ch == "5":
        break
    else:
        print("Invalid Choice")
