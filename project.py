student = [
    {
        "id": 201,
        "name": "kahan",
        "course": "python",
        "marks": 83
    },
    {
        "id": 202,
        "name": "Bob",
        "course": "python",
        "marks": 87
    },  
    {
        "id": 203,
        "name": "Charlie",
        "course": "python",
        "marks": 90
    },
    {
        "id": 204,
        "name": "David",
        "course": "python",
        "marks": 85
    },
    {
        "id": 205,
        "name": "Eve",
        "course": "python",
        "marks": 88
    },
];
print("---------------------")
print("Welcome to the Student Management System")
while True:
    print("1. Add student")
    print("2. Display all student")
    print("3. Update student information")
    print("4. Delete student")
    print("5. Display subject offered")
    print("6. Exit")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        id = int(input("Enter student id: "))
        name = input("Enter student name: ")
        course = input("Enter student course: ")
        marks = int(input("Enter student marks: "))
        student.append({
            "id": id,
            "name": name,
            "course": course,
            "marks": marks
        })
        print("Student added successfully!")
    elif choice == 2:
        for s in student:
            print(s)
    elif choice == 3:
        id = int(input("Enter student id to update: "))
        for s in student:
            if s["id"] == id:
                s["name"] = input("Enter new name: ")
                s["course"] = input("Enter new course: ")
                s["marks"] = int(input("Enter new marks: "))
                print("Student updated successfully!")
                break
        else:
            print("Student not found!")
    elif choice == 4:
        id = int(input("Enter student id to delete: "))
        for s in student:
            if s["id"] == id:
                student.remove(s)
                print("Student deleted successfully!")
                break
        else:
            print("Student not found!")
    elif choice == 5:
        print("Subjects offered:")
        print("- Python")
        print("- Java")
        print("- C++")
    elif choice == 6:
        break
    else:
        print("Invalid choice! Please try again.")
        