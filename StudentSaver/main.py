with open("students.txt", "w") as file:
    

    for i in range(3):
        student = input("Enter student name: ")
        file.write(student + "\n")
print("Students successfully saved.")