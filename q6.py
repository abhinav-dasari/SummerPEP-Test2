#Question 6

# Write a complete program that does all of the following: 
# a) Creates a module called student_utils.py with: 
# •  A function get_grade(avg) that returns grade using default argument for pass_mark=40 
# •  A function calculate_average(*marks) using *args b) In the main program, import student_utils and: 
# •  Accept details for 3 students (name, 3 subject marks) from the user 
# •  Calculate average and grade for each student 
# •  Use exception handling to catch invalid marks (non-numeric or < 0 or > 100) 
# c) Write the report to a text file 'report.txt' in this 
# format: 
# Name: Priya | Average: 87.33 | Grade: A 
# Name: Raj   | Average: 54.00 | Grade: C 
# d) Also save all student data to a JSON file 'students.json' 
# e) Read back both files and print their contents to the console 
# f) Use readlines() to read 'report.txt' line by line and print each line with its line number 

import student_utils
import json

students = []
report_lines = []

for i in range(3):
    print("\nEnter details of Student", i + 1)

    try:
        name = input("Enter name: ")

        marks = []

        for j in range(3):
            mark = float(input(f"Enter marks for subject {j+1}: "))
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100")

            marks.append(mark)
        average = student_utils.calculate_average(*marks)
        grade = student_utils.get_grade(average)

        print("\nName:", name)
        print("Average:", round(average,2))
        print("Grade:", grade)

        students.append({
            "Name": name,
            "Marks": marks,
            "Average": round(average,2),
            "Grade": grade
        })

        report_lines.append(
            f"Name: {name} | Average: {average:.2f} | Grade: {grade}\n"
        )

    except ValueError as e:
        print("Invalid marks:", e)

    except Exception as e:
        print("Error:", e)


with open("report.txt", "w") as file:
    file.writelines(report_lines)

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("\nReport file contents:")
with open("report.txt", "r") as file:
    lines = file.readlines()

    for number, line in enumerate(lines, start=1):
        print(number, ":", line.strip())

print("\nJSON file contents:")
with open("students.json", "r") as file:
    data = json.load(file)

    print(json.dumps(data, indent=4))