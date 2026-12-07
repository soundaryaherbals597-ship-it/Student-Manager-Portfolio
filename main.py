import json
import os
def get_mark(subject):
    while True:
        try:
            mark = int(input(subject + ": "))

            if 0 <= mark <= 100:
                return mark
            else:
                print("Enter marks between 0 and 100!")

        except ValueError:
            print("Please enter numbers only!")

if os.path.exists("students.json"):
    with open("students.json", "r") as file:
        students = json.load(file)
else:
    students = []
while True:

    print("\n===== STUDENT MARK MANAGER =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Exit")
    print("7. Class Performance Summary")

    choice = input("Enter your choice: ")

    if choice == "1":
        while True:
          name = input("Enter student name: ")

          if name.strip() == "":
             print("Student name cannot be empty! Try again.")
          else:
             break

        while True:
          roll_no = input("Enter roll number: ")

          duplicate = False

          for student in students:
              if student["roll_no"] == roll_no:
                 duplicate = True
                 break

          if duplicate:
              print("Roll number already exists! Try another.")
          else:
              break

        print("\nEnter marks out of 100")
        maths = get_mark("Maths")
        physics = get_mark("Physics")
        chemistry = get_mark("Chemistry")
        english = get_mark("English")
        computer = get_mark("Computer Science")
        

        total = maths + physics + chemistry + english + computer
        average = total / 5
        percentage = (total / 500) * 100

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "F"

        student = {
            "name": name,
            "roll_no": roll_no,
            "maths": maths,
            "physics": physics,
            "chemistry": chemistry,
            "english": english,
            "computer": computer,
            "total": total,
            "average": average,
            "grade": grade
        }
        students.append(student)

        with open("students.json", "w") as file:
            json.dump(students, file, indent=4)

        print("Student added successfully!")

        
    elif choice == "2":

        if len(students) == 0:
            print("No student records found!")

        else:
            for student in students:
                print("\n------------------------------")
                print("Name:", student["name"])
                print("Roll Number:", student["roll_no"])
                print("Maths:", student["maths"])
                print("Physics:", student["physics"])
                print("Chemistry:", student["chemistry"])
                print("English:", student["english"])
                print("Computer Science:", student["computer"])
                print("Total:", student["total"])
                print("Average:", student["average"])
                print("Grade:", student["grade"])
                print("------------------------------")

    elif choice == "3":

        search_roll = input("Enter roll number to search: ")
        found = False

        for student in students:
            if student["roll_no"] == search_roll:
                print("Name:", student["name"])
                print("Roll Number:", student["roll_no"])
                print("Maths:", student["maths"])
                print("Physics:", student["physics"])
                print("Chemistry:", student["chemistry"])
                print("English:", student["english"])
                print("Computer Science:", student["computer"])
                print("Total:", student["total"])
                print("Average:", student["average"])
                print("Grade:", student["grade"])
                found = True
                break

        if found == False:
            print("Student not found!")

    elif choice == "4":

        search_roll = input("Enter roll number to update: ")
        found = False

        for student in students:

            if student["roll_no"] == search_roll:

                print("Student found:", student["name"])
                print("\nEnter the updated marks")

                student["maths"] = get_mark("Maths")
                student["physics"] = get_mark("Physics")
                student["chemistry"] = get_mark("Chemistry")
                student["english"] = get_mark("English")
                student["computer"] = get_mark("Computer Science")

                total = (
                    student["maths"] +
                    student["physics"] +
                    student["chemistry"] +
                    student["english"] +
                    student["computer"]
                )

                average = total / 5
                percentage = (total / 500) * 100

                if percentage >= 90:
                    grade = "A+"
                elif percentage >= 80:
                    grade = "A"
                elif percentage >= 70:
                    grade = "B"
                elif percentage >= 60:
                    grade = "C"
                elif percentage >= 50:
                    grade = "D"
                else:
                    grade = "F"

                student["total"] = total
                student["average"] = average
                student["grade"] = grade
                with open("students.json", "w") as file:
                   json.dump(students, file, indent=4)

                print("\nMarks updated successfully!")
                print("------------------------------")
                print("Name:", student["name"])
                print("Roll Number:", student["roll_no"])
                print("Maths:", student["maths"])
                print("Physics:", student["physics"])
                print("Chemistry:", student["chemistry"])
                print("English:", student["english"])
                print("Computer Science:", student["computer"])
                print("Total:", student["total"])
                print("Average:", student["average"])
                print("Grade:", student["grade"])
                print("------------------------------")
                found = True
                break

        if found == False:
            print("Student not found!")

    elif choice == "5":

        delete_roll = input("Enter roll number to delete: ")
        found = False

        for student in students:

            if student["roll_no"] == delete_roll:

                students.remove(student)
                
                with open("students.json", "w") as file:
                   json.dump(students, file, indent=4)

                print("Student", student["name"], "with Roll Number",
                student["roll_no"], "deleted successfully!")
                found = True
                break

        if found == False:
            print("Student not found!")


    elif choice == "6":

       print("Thank you for using Student Mark Manager!")
       break

    elif choice == "7":

       if len(students) == 0:
         print("No student records found!")

       else:
         total_marks = 0

         highest = students[0]
         lowest = students[0]

         for student in students:
            total_marks += student["total"]

            if student["total"] > highest["total"]:
                highest = student

            if student["total"] < lowest["total"]:
                lowest = student

    class_average = total_marks / (len(students) * 5)

    print("\n===== CLASS PERFORMANCE SUMMARY =====")
    print("Total Students:", len(students))
    print("Class Average:", round(class_average, 2))
    print("Top Student:", highest["name"])
    print("Highest Total:", highest["total"])
    print("Lowest Student:", lowest["name"])
    print("Lowest Total:", lowest["total"])

else:
    print("Invalid choice! Please try again.")

        
