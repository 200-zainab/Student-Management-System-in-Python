'''
Project : Student Management System
Author  : Zainab Mahmoud
Date    : 22/8/2025

'''


import ast

print("Welcome to the Student Management System")

#File Opening
with open("students.txt", "r") as f:
    content = f.read().strip()
    STU_DIR = ast.literal_eval(content) if content else {}

print("To add new student: 1")
print("To view all students: 2")
print("To search for a student: 3")
print("To update student info: 4")
print("To delete student: 5")

process_num = int(input())

if process_num == 1:
    student_id = input("Enter student ID: \n")
    student_name = input("Enter student name: \n")
    student_age = int(input("Enter student age: \n"))
    student_courses = input("Enter student courses (comma separated): \n").split(",")
    student_courses = set(c.strip() for c in student_courses)

    STU_DIR[student_id] = {
        "name": student_name,
        "age": student_age,
        "courses": student_courses
    }

elif process_num == 2:
    for x, obj in STU_DIR.items():
        print(x)
        for y in obj:
            print(y + ':', obj[y])

elif process_num == 3:
    print("To search with ID enter: 1")
    print("To search with name enter: 2")
    search_num = int(input())
    if search_num == 1:
        ID = input("Please enter student ID: ")
        print("Student found:", STU_DIR.get(ID, "Not found"))
    elif search_num == 2:
        name = input("Please enter the student name: ").lower()
        found = False
        for x, obj in STU_DIR.items():
            if obj["name"].lower() == name:
                print("Student found:", obj)
                found = True
        if not found:
            print("Student not found")

elif process_num == 4:
    ID_info = input("Please enter student ID to Update INFO: ")
    if ID_info in STU_DIR:
        print("Student exists, to add a course press 1, to remove course press 2: ")
        process = int(input())

        if not isinstance(STU_DIR[ID_info]["courses"], set):
            STU_DIR[ID_info]["courses"] = set(
                c.strip() for c in str(STU_DIR[ID_info]["courses"]).split(",") if c.strip()
            )

        if process == 1:
            courses_input = input("Enter course(s) to add (comma separated if multiple): ").strip()
            if "," in courses_input:
                courses = [c.strip() for c in courses_input.split(",") if c.strip()]
                STU_DIR[ID_info]["courses"].update(courses)
            else:
                if courses_input:
                    STU_DIR[ID_info]["courses"].add(courses_input)
            print("Course(s) added successfully!")

        elif process == 2:
            course = input("Enter course to remove: ").strip()
            if course in STU_DIR[ID_info]["courses"]:
                STU_DIR[ID_info]["courses"].remove(course)
                print("Course removed successfully!")
            else:
                print("Course not found.")
        else:
            print("Invalid choice")
    else:
        print("Student not found")

elif process_num == 5:
    id_del = input("Enter student ID to delete: ")
    if id_del in STU_DIR:
        STU_DIR.pop(id_del)
        print("Deleted successfully")



with open("students.txt", "w") as f:
    f.write(str(STU_DIR))
