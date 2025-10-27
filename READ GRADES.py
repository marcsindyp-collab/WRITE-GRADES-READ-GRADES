# This program reads the grades.csv file and prints the data in table form.

import csv

def read_grades():
    with open("grades.csv", "r") as file:
        reader = csv.reader(file)
        data = list(reader)

        # Print the header
        print("{:<15}{:<15}{:<10}{:<10}{:<10}".format("First Name", "Last Name", "Exam 1", "Exam 2", "Exam 3"))
        print("-" * 60)

        # Skip the header row and print the rest
        for row in data[1:]:
            print("{:<15}{:<15}{:<10}{:<10}{:<10}".format(row[0], row[1], row[2], row[3], row[4]))

def main():
    read_grades()

if __name__ == "__main__":
    main()
