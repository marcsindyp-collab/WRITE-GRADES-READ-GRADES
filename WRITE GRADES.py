# This program lets an instructor enter student names and three exam grades.
# It saves the information to a file called grades.csv.

import csv

def write_grades():
    num_students = int(input("How many students do you want to enter? "))

    # Create or overwrite grades.csv and add a header row
    with open("grades.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["First Name", "Last Name", "Exam 1", "Exam 2", "Exam 3"])

        # Ask for student information
        for i in range(num_students):
            print("\nStudent", i + 1)
            first = input("First name: ")
            last = input("Last name: ")
            exam1 = int(input("Exam 1 grade: "))
            exam2 = int(input("Exam 2 grade: "))
            exam3 = int(input("Exam 3 grade: "))

            writer.writerow([first, last, exam1, exam2, exam3])

    print("\ngrades.csv file created.")

def main():
    write_grades()

if __name__ == "__main__":
    main()
