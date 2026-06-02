import os
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

students = []


class EmptyFolderError(Exception):
    pass


def evaluate_grade(score):
    if 90 <= score <= 100:
        return "A", "Excellent"
    elif score >= 75:
        return "B", "Very Good"
    elif score >= 60:
        return "C", "Good"
    elif score >= 40:
        return "D", "Average"
    else:
        return "F", "Needs Improvement"


def calculate_fee(tuition, hostel=0, transport=0):
    scholarship = 0

    if tuition >= 60000:
        scholarship = 5000

    total = tuition + hostel + transport - scholarship

    return total, scholarship


def bubble_sort(data):
    n = len(data)

    for i in range(n):
        for j in range(n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]

    return data


def linear_search(data, target):
    for i in range(len(data)):
        if data[i] == target:
            return i
    return -1


def scan_directory(path):
    try:
        if not os.path.exists(path):
            raise FileNotFoundError("Invalid Directory Path!")

        print("\nDirectory Structure\n")

        for root, dirs, files in os.walk(path):

            level = root.replace(path, "").count(os.sep)
            indent = " " * 4 * level

            print(f"{indent}{os.path.basename(root)}/")

            sub_indent = " " * 4 * (level + 1)

            for file in files:
                print(f"{sub_indent}{file}")

            if not files and not dirs:
                raise EmptyFolderError(
                    f"Empty Folder Found: {root}"
                )

    except FileNotFoundError as e:
        print("Error:", e)

    except EmptyFolderError as e:
        print("Custom Error:", e)

    except Exception as e:
        print("Unexpected Error:", e)


while True:

    print("\n" + "=" * 50)
    print(" SMART CAMPUS INFORMATION SYSTEM ")
    print("=" * 50)

    print("1. Student Registration")
    print("2. Course Enrollment")
    print("3. Display Student Records")
    print("4. Sorting and Searching Student IDs")
    print("5. Student Fee Calculation")
    print("6. Save and Read Academic Records")
    print("7. Student Performance Analysis")
    print("8. Event Participation Analysis")
    print("9. Directory Scanning")
    print("10. Exit")

    choice = input("\nEnter Your Choice: ")

    # -------------------------------------------------
    # 1. Student Registration
    # -------------------------------------------------

    if choice == "1":

        student_id = random.randint(1000, 9999)

        name = input("Enter Student Name: ")

        try:
            age = int(input("Enter Age: "))
            score = float(input("Enter Exam Score: "))
        except ValueError:
            print("Invalid Input!")
            continue

        grade, remark = evaluate_grade(score)

        student = {
            "ID": student_id,
            "Name": name,
            "Age": age,
            "Score": score,
            "Grade": grade,
            "Remark": remark,
            "Courses": [],
            "Fee": 0
        }

        students.append(student)

        print("\nStudent Registered Successfully!")
        print("Generated Student ID:", student_id)
        print("Grade:", grade)
        print("Remark:", remark)

    # -------------------------------------------------
    # 2. Course Enrollment
    # -------------------------------------------------

    elif choice == "2":

        if len(students) == 0:
            print("\nNo Students Registered!")

        else:

            print("\nRegistered Students")

            for student in students:
                print(student["ID"], "-", student["Name"])

            try:
                sid = int(input("\nEnter Student ID: "))
            except ValueError:
                print("Invalid Student ID!")
                continue

            found = False

            for student in students:

                if student["ID"] == sid:

                    found = True

                    print(
                        "\nCourse Enrollment for",
                        student["Name"]
                    )

                    while True:

                        if len(student["Courses"]) >= 5:
                            print(
                                "Maximum 5 Courses Allowed!"
                            )
                            break

                        course = input(
                            "Enter Course Name (or done): "
                        )

                        if course.lower() == "done":
                            break

                        try:
                            credits = int(
                                input("Enter Credits: ")
                            )

                            if credits <= 0:
                                print(
                                    "Credits Must Be Positive!"
                                )
                                continue

                        except ValueError:
                            print("Invalid Credits!")
                            continue

                        student["Courses"].append(
                            (course, credits)
                        )

                        print("Course Added Successfully!")

            if not found:
                print("Student ID Not Found!")

    # -------------------------------------------------
    # 3. Display Records
    # -------------------------------------------------

    elif choice == "3":

        if len(students) == 0:
            print("\nNo Student Records Found!")

        else:

            print("\nStudent Records")

            for student in students:

                print("-" * 40)
                print("ID:", student["ID"])
                print("Name:", student["Name"])
                print("Age:", student["Age"])
                print("Score:", student["Score"])
                print("Grade:", student["Grade"])
                print("Remark:", student["Remark"])
                print("Fee:", student["Fee"])

                print("Courses:")

                if len(student["Courses"]) == 0:
                    print("No Courses Enrolled")

                else:
                    for course, credit in student["Courses"]:
                        print(course,
                              "-",
                              credit,
                              "Credits")

    # -------------------------------------------------
    # 4. Sorting & Searching
    # -------------------------------------------------

    elif choice == "4":

        if len(students) == 0:
            print("\nNo Student Data Available!")

        else:

            student_ids = []

            for student in students:
                student_ids.append(student["ID"])

            sorted_ids = bubble_sort(student_ids)

            print(
                "\nSorted Student IDs:",
                sorted_ids
            )

            try:
                target = int(
                    input(
                        "Enter Student ID to Search: "
                    )
                )
            except ValueError:
                print("Invalid ID!")
                continue

            position = linear_search(
                sorted_ids,
                target
            )

            if position != -1:

                print("\nStudent Found!")

                for student in students:

                    if student["ID"] == target:

                        print(
                            "Name:",
                            student["Name"]
                        )

                        print(
                            "Grade:",
                            student["Grade"]
                        )

            else:
                print("Student Not Found!")

    # -------------------------------------------------
    # 5. Fee Calculation
    # -------------------------------------------------

    elif choice == "5":

        if len(students) == 0:
            print("\nNo Students Registered!")

        else:

            print("\nRegistered Students")

            for student in students:
                print(student["ID"], "-", student["Name"])

            try:
                sid = int(
                    input("\nEnter Student ID: ")
                )
            except ValueError:
                print("Invalid ID!")
                continue

            found = False

            for student in students:

                if student["ID"] == sid:

                    found = True

                    try:

                        tuition = float(
                            input(
                                "Enter Tuition Fee: "
                            )
                        )

                        hostel = float(
                            input(
                                "Enter Hostel Fee: "
                            )
                        )

                        transport = float(
                            input(
                                "Enter Transport Fee: "
                            )
                        )

                    except ValueError:
                        print("Invalid Fee Amount!")
                        continue

                    total_fee, scholarship = (
                        calculate_fee(
                            tuition,
                            hostel,
                            transport
                        )
                    )

                    student["Fee"] = total_fee

                    print(
                        "Scholarship:",
                        scholarship
                    )

                    print(
                        "Total Fee:",
                        total_fee
                    )

            if not found:
                print("Student ID Not Found!")

    # -------------------------------------------------
    # 6. File Handling
    # -------------------------------------------------

    elif choice == "6":

        with open(
            "campus_records.txt",
            "w"
        ) as file:

            file.write(
                "ID,Name,Age,Score,Grade,Fee\n"
            )

            for student in students:

                file.write(
                    f"{student['ID']},"
                    f"{student['Name']},"
                    f"{student['Age']},"
                    f"{student['Score']},"
                    f"{student['Grade']},"
                    f"{student['Fee']}\n"
                )

        print("\nRecords Saved Successfully!")

        with open(
            "campus_records.txt",
            "r"
        ) as file:

            print("\nStored Records\n")

            for line in file:
                print(line.strip())

    # -------------------------------------------------
    # 7. Performance Analysis
    # -------------------------------------------------

    elif choice == "7":

        if len(students) == 0:
            print("\nNo Student Data Available!")

        else:

            names = [
                student["Name"]
                for student in students
            ]

            scores = [
                student["Score"]
                for student in students
            ]

            score_array = np.array(scores)

            print("\nPerformance Analysis")

            print(
                "Average Score:",
                np.mean(score_array)
            )

            print(
                "Highest Score:",
                np.max(score_array)
            )

            print(
                "Lowest Score:",
                np.min(score_array)
            )

            print(
                "Standard Deviation:",
                np.std(score_array)
            )

            df = pd.DataFrame({
                "Name": names,
                "Score": scores
            })

            print("\nStudent Data")
            print(df)

            topper = names[
                np.argmax(score_array)
            ]

            print(
                "\nCampus Topper:",
                topper
            )

            plt.bar(names, scores)
            plt.title(
                "Student Performance"
            )
            plt.xlabel("Students")
            plt.ylabel("Scores")
            plt.tight_layout()
            plt.show()

    # -------------------------------------------------
    # 8. Event Participation Analysis
    # -------------------------------------------------

    elif choice == "8":

        if len(students) < 2:
            print(
                "\nRegister at least 2 students!"
            )

        else:

            student_names = [
                student["Name"]
                for student in students
            ]

            event_A = set(
                random.sample(
                    student_names,
                    random.randint(
                        1,
                        len(student_names)
                    )
                )
            )

            event_B = set(
                random.sample(
                    student_names,
                    random.randint(
                        1,
                        len(student_names)
                    )
                )
            )

            print("\nEvent A Participants")
            print(event_A)

            print("\nEvent B Participants")
            print(event_B)

            print("\nCommon Participants")
            print(event_A & event_B)

            print("\nAll Participants")
            print(event_A | event_B)

            print("\nOnly Event A")
            print(event_A - event_B)

            print("\nOnly Event B")
            print(event_B - event_A)

    # -------------------------------------------------
    # 9. Directory Scanning
    # -------------------------------------------------

    elif choice == "9":

        directory = input(
            "Enter Directory Path: "
        )

        scan_directory(directory)

    # -------------------------------------------------
    # 10. Exit
    # -------------------------------------------------

    elif choice == "10":

        print("\nExiting Program...")
        print("Thank You!")
        break

    else:
        print("\nInvalid Choice!")
