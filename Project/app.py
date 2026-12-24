"""
Project Title : Student Transcript and GPA Management System
Student Name  : Sohail Abbas
Reg. No.      : FA26-BAI-051
Course        : CSC 101 - Introduction to ICT
Problem       : Problem 3
"""

# Academic limits (change them here and the whole program follows)
LOW_GPA_LIMIT = 2.0      # GPA below this is "low" (warning / probation / not passing)
DEANS_LIST_GPA = 3.5     # GPA at or above this earns Dean's List

# Student data (parallel lists), pre-loaded with sample students
#   reg_nos[i]   -> registration number, e.g. "FA26-BCS-001"
#   names[i]     -> student name (stored with title())
#   records[i] -> list of semesters; a semester is a list of courses;
#                 a course is [name, credit_hours, marks]
reg_nos = ["FA26-BCS-001", "FA26-BCS-002", "FA26-BCS-003", "SP26-BSE-014"]
names = ["Ayesha Khan", "Bilal Ahmed", "Sara Malik", "Usman Tariq"]
records = [
    # Ayesha Khan (Retakes failed Sem 1 course in Sem 2)
    [
        # Semester 1
        [
            ["Programming Fundamentals", 4, 42],  # Failed (< 50)
            ["Applications of ICT", 3, 58],
            ["Functional English", 3, 64],
            ["International Relations", 2, 51],
            ["Islamic Studies", 2, 60],
            ["Fehm-e-Quran I", 1, 55]
        ],
        # Semester 2
        [
            ["Programming Fundamentals", 4, 68],  # Retaken from Sem 1
            ["Object Oriented Programming", 4, 56],
            ["Discrete Structures", 3, 40],       # Failed (< 50)
            ["Digital Logic Design", 4, 53],
            ["Multivariable Calculus", 3, 69],
            ["Expository Writing", 3, 58]
        ]
    ],

    # Bilal Ahmed (Repeats failed Sem 1 courses in Sem 2)
    [
        # Semester 1
        [
            ["Programming Fundamentals", 4, 45],  # Failed (< 50)
            ["Applications of ICT", 3, 60],
            ["Functional English", 3, 55],
            ["International Relations", 2, 38],   # Failed (< 50)
            ["Islamic Studies", 2, 65],
            ["Fehm-e-Quran I", 1, 70]
        ],
        # Semester 2
        [
            ["Programming Fundamentals", 4, 58],  # Retaken (Passed)
            ["International Relations", 2, 42],   # Retaken (Failed again)
            ["Discrete Structures", 3, 52],
            ["Expository Writing", 3, 34],
            ["Multivariable Calculus", 3, 48]
        ]
    ],

    # Sara Malik (Repeats failed Sem 1 course in Sem 2, Sem 2 course in Sem 3)
    [
        # Semester 1
        [
            ["Programming Fundamentals", 4, 66],
            ["Applications of ICT", 3, 77],
            ["Functional English", 3, 70],
            ["International Relations", 2, 72],
            ["Islamic Studies", 2, 80],
            ["Fehm-e-Quran I", 1, 85]
        ],
        # Semester 2
        [
            ["Object Oriented Programming", 4, 71],
            ["Discrete Structures", 3, 68],
            ["Digital Logic Design", 4, 74],
            ["Multivariable Calculus", 3, 45],
            ["Expository Writing", 3, 76]
        ],
        # Semester 3
        [
            ["Multivariable Calculus", 3, 82],    # Retaken
            ["Data Structures", 4, 79]
        ]
    ],

    # Usman Tariq (No retakes)
    [
        # Semester 1
        [
            ["Programming Fundamentals", 4, 97],
            ["Applications of ICT", 3, 91],
            ["Functional English", 3, 89],
            ["International Relations", 2, 93],
            ["Islamic Studies", 2, 94],
            ["Fehm-e-Quran I", 1, 98]
        ],
        # Semester 2
        [
            ["Object Oriented Programming", 4, 94],
            ["Discrete Structures", 3, 96],
            ["Digital Logic Design", 4, 92],
            ["Multivariable Calculus", 3, 90],
            ["Expository Writing", 3, 95]
        ]
    ]
]


def read_name():
     # Reads a name (letters and spaces only) and returns it with title().
    while (True):
        name = input("Student Name: ").strip()
        if (name == ""):
            print("Error: input cannot be empty. Please try again.")
            continue
        correct = True
        for ch in name:
            if not (ch.isalpha() or ch == " "):
                correct = False
        if (correct):
            return name.title()
        print("Error: a name may contain only letters and spaces.")


def read_reg_no():
    # Reads a registration number, validates format, returns it upper case.
    while(True):
        is_reg_no = True
        reg_no = input("Registration No. (e.g. FA26-BCS-001): ").strip().upper()
        if len(reg_no) != 12:
            is_reg_no = False
        elif reg_no[4] != "-" or reg_no[8] != "-":
            is_reg_no = False
        elif reg_no[:2] not in ["FA", "SP"]:
            is_reg_no = False
        elif not reg_no[2:4].isdigit():
            is_reg_no = False
        elif not reg_no[5:8].isalpha():
            is_reg_no = False
        elif not reg_no[9:].isdigit():
            is_reg_no = False
        if (is_reg_no):
            return reg_no
        else:
            print("Error: wrong format. Use FA26-BCS-001 (FA/SP, 2-digit year, 3 letters, 3 digits).")


def current_semster ():
    # Reads a whole number in [1, 8].
    while(True):
        try:
            current_semster = int(input("Current Semster (1-8):"))
            if (current_semster > 8 or current_semster < 1):
                print("Invalid Semster Number: Enter between 1 and 8 ")
            else:
                return current_semster
        except ValueError:
            print("Error: please enter a whole number.")


def courses(courses_count):
    # Reads name, credit hours and marks of each course of one semester (with validation).
    semster_courses = []
    i = 1
    while (i <= courses_count):

        while (True):
            course = input(f"Course {i}: ").strip()
            if course == "":
                print("Error: course name cannot be empty")
            elif not all(ch.isalpha() or ch in " -" for ch in course):
                print("Error: Enter only alphabets (spaces and - allowed)")
            elif not any(ch.isalpha() for ch in course):
                print("Error: Course name must contain at least one letter")
            elif (course.lower() in [item[0].lower() for item in semster_courses]):
                print("Error: course already entered in this semester")
            else:
                break

        while (True):
            text = input("Credit Hour(1-4): ").strip()
            if text in ["1", "2", "3", "4"]:
                credit_hour = eval(text)
                break
            print("Error: Enter a whole number from 1 to 4")

        while (True):
            try:
                marks = int(input("Marks (0-100): "))
                if (marks <= 100 and marks >= 0):
                    break
                else:
                    print("Error: Enter Between (0-100)")
            except Exception:
                print("Error: Enter Number, not string/character")
        semster_courses.append([course, credit_hour, marks])
        i = i + 1 
    return semster_courses


def add_courses():
    # Reads the number of semesters, then the courses of every semester.
    semster = current_semster()
    all_semster = []
    i = 1
    while(i <= semster):
        try:
            no_of_courses = int(input(f"Courses for Semster {i} (1-6):"))
            if (no_of_courses > 6 or no_of_courses < 1):
                print("Invalid Number of Courses! Enter Between 1 and 6")
                continue
        except ValueError:
            print("Invalid Input! Enter Number (1-6), not Character/String")
            continue
        total_courses = courses(no_of_courses)
        all_semster.append(total_courses)
        i = i + 1
    return all_semster


def get_grade(marks):
    # Converts marks (0-100) into a letter grade using a long if-elif chain.
    if marks >= 85:
        return "A"
    elif marks >= 80:
        return "A-"
    elif marks >= 75:
        return "B+"
    elif marks >= 71:
        return "B"
    elif marks >= 68:
        return "B-"
    elif marks >= 64:
        return "C+"
    elif marks >= 61:
        return "C"
    elif marks >= 58:
        return "C-"
    elif marks >= 54:
        return "D+"
    elif marks >= 50:
        return "D"
    else:
        return "F"


def grade_points(grade):
    # Converts a letter grade into grade points (4.0 scale).
    if grade == "A":
        return 4.0
    elif grade == "A-":
        return 3.7
    elif grade == "B+":
        return 3.3
    elif grade == "B":
        return 3.0
    elif grade == "B-":
        return 2.7
    elif grade == "C+":
        return 2.3
    elif grade == "C":
        return 2.0
    elif grade == "C-":
        return 1.7
    elif grade == "D+":
        return 1.3
    elif grade == "D":
        return 1.0
    else:
        return 0.0


def semster_gpa(records):
    # Returns the SGPA of every semester of every student (weighted by credit hours).
    all_student_sgpa = []
    for i in range (len(records)):
        student = records[i]
        student_sgpa = []
        for j in range (len(student)):
            semster = student[j]
            total_credit = 0
            total_point = 0
            for course_no in range (len(semster)):
                marks = semster[course_no][2]
                credit_hours = semster[course_no][1]
                grade = get_grade(marks)
                gpa = grade_points(grade)
                total_point = total_point + (gpa * credit_hours)
                total_credit = total_credit + credit_hours
            sgpa = round(total_point / total_credit, 2)
            student_sgpa.append(sgpa)
        all_student_sgpa.append(student_sgpa)
    return all_student_sgpa


def retaken_course(student, course_no, semster):
    # Returns True if this course was failed and taken again in a later semester.
    semsters = student[semster]
    if (get_grade(semsters[course_no][2]) == 'F'):
        for later in range (semster + 1, len(student)):
            semster_check = student[later]
            for k in range(len(semster_check)):
                if (semster_check[k][0].lower() == semsters[course_no][0].lower()):
                    return True
    return False        


def compute_cgpa(records):
    # Returns the CGPA of every student; a retaken failed course is replaced, not counted twice.
    sgpa = semster_gpa(records)
    all_student_cgpa = []
    for i in range (len(records)):
        student = records[i]
        cummulative_credit = 0
        cummulative_point = 0
        for j in range (len(student)):
            semster = student[j]
            total_credit = 0
            replaced_credit = 0
            for course_no in range (len(semster)):
                credit_hours = semster[course_no][1]
                total_credit = total_credit + credit_hours
                if (retaken_course(student, course_no, j)):
                    replaced_credit = replaced_credit + credit_hours  
                    
            cummulative_point = cummulative_point + (sgpa[i][j] * total_credit)
            cummulative_credit = cummulative_credit + (total_credit - replaced_credit)
        cgpa = round(cummulative_point / cummulative_credit, 2)
        all_student_cgpa.append(cgpa)
    return all_student_cgpa


def student_standing(gpa, prev_gpa=4.0):
    # Low GPA twice in a row = Probation, low GPA once = Warning.
    if gpa < LOW_GPA_LIMIT:
        if prev_gpa < LOW_GPA_LIMIT:
            return "Probation"
        else:
            return "Warning"
    else:
        if gpa >= DEANS_LIST_GPA:
            return "Dean's List"
        else:
            return "Good Standing"


def add_student ():
    # Add new Student 
    reg_no = read_reg_no()
    for i in range (len(reg_nos)):
        if (reg_no == reg_nos[i]):
            print("Error: this registration number already exists. Student not added.")
            return
    name = read_name()
    semesters = add_courses()
    names.append(name)
    reg_nos.append(reg_no)
    records.append(semesters)
    print(f"\nStudent {name} ({reg_no}) added successfully.")


def rank_student():
    # Sorts students by CGPA with bubble sort (own code) and returns their indexes, highest first.
    cgpa = compute_cgpa(records)
    index_list = list(range(len(cgpa)))
    for j in range(len(cgpa)):
        for i in range(len(cgpa)-1):
            if (cgpa[i] < cgpa[i+1]):
                cgpa[i] , cgpa[i+1] = cgpa[i+1] , cgpa[i]
                index_list[i], index_list[i+1] = index_list[i+1], index_list[i]
    return index_list   

def list_students(title = " ALL STUDENT LIST ", rank = False):
    # Prints the student table; rank=True prints it sorted by CGPA.
    if (rank == False):
        print("="*73)
        print(" "*29 + title)
        print("="*73)
        print(f"|No.\t|Reg No\t\t|Name\t\t|Sems\t|CGPA\t|Grade Standing\t|")
        print("-"*73)
        for i in range(len(names)):
            student = records[i]
            sgpa = semster_gpa(records)[i]
            cgpa = compute_cgpa(records)[i]
            print(f"|{i+1}\t|{reg_nos[i]}\t|{names[i]}\t|{len(student)}\t|{cgpa}\t|", end="")
            if len(sgpa) > 1:
                print(f"{student_standing(sgpa[len(sgpa)-1], sgpa[len(sgpa)-2])}\t|")
            else:
                print(f"{student_standing(sgpa[len(sgpa)-1])}\t|")
        print("-"*73)
        print(f" Total Students     : {len(records)}")

    elif (rank == True):
        print("="*73)
        print(" "*29 + title)
        print("="*73)
        print(f"|No.\t|Reg No\t\t|Name\t\t|Sems\t|CGPA\t|Grade Standing\t|")
        print("-"*73)
        sorted_rank = rank_student()
        rank_no = 1
        for i in sorted_rank:
            student = records[i]
            sgpa = semster_gpa(records)[i]
            cgpa = compute_cgpa(records)[i]
            print(f"|{rank_no}\t|{reg_nos[i]}\t|{names[i]}\t|{len(student)}\t|{cgpa}\t|", end="")
            if len(sgpa) > 1:
                print(f"{student_standing(sgpa[len(sgpa)-1], sgpa[len(sgpa)-2])}\t|")
            else:
                print(f"{student_standing(sgpa[len(sgpa)-1])}\t|")
            rank_no = rank_no + 1
        print("-"*73)
        print(f" Total Students     : {len(records)}")



def search_student():
    # Searches by registration number (full/partial) or by part of the name, then prints matches.
    print("\n==== Search Students ====")
    print("1. By registration number (full or partial)")
    print("2. By name (partial, any case)")
    choose = 0
    while(choose > 2 or choose < 1):
        try:
            choose = int(input("Search by (1-2): "))
            if (choose > 2 or choose < 1):
                print("Error: Choose must be 1 or 2")
        except ValueError:
            print("Invalid Input: Enter Number, Not string / character")

    searched_records = []
    searched_names = []
    searched_reg_nos = []
    if (choose == 1):
        search  = input("Search for: ").strip().upper()
        if search == "":
            print("Error: search text cannot be empty")
            return
        for i in range (len(reg_nos)):
            if (reg_nos[i].find(search) != -1):
                searched_names.append(names[i])
                searched_reg_nos.append(reg_nos[i])
                searched_records.append(records[i])
        if len(searched_reg_nos) == 0:
            print(f"No Student matched with {search}")
            return

    elif (choose == 2):
        search = input("Search for: ").strip()
        if search == "":
            print("Error: search text cannot be empty")
            return
        for i in range (len(reg_nos)):
            if (names[i].lower().find(search.lower()) != -1):
                searched_names.append(names[i])
                searched_reg_nos.append(reg_nos[i])
                searched_records.append(records[i])
        if len(searched_names) == 0:
            print(f"No Student matched with {search}")
            return
        
    print("="*27 + " SEARCHED STUDENT LIST " + "="*27)
    print("-"*73)
    print(f"|No.\t|Reg No\t\t|Name\t\t|Sems\t|CGPA\t|Grade Standing\t|")
    print("-"*73)
    for i in range(len(searched_names)):
        student = searched_records[i]
        sgpa = semster_gpa(searched_records)[i]
        cgpa = compute_cgpa(searched_records)[i]
        print(f"|{i+1}\t|{searched_reg_nos[i]}\t|{searched_names[i]}\t|{len(student)}\t|{cgpa}\t|", end="")
        if len(sgpa) > 1:
            print(f"{student_standing(sgpa[len(sgpa)-1], sgpa[len(sgpa)-2])}\t|")
        else:
            print(f"{student_standing(sgpa[len(sgpa)-1])}\t|")
    print("-"*73)
    print(f"|Total Students {len(searched_records)}|")
    print("-"*18)
        

def update_student():
    # Changes a student's name, registration number, marks of one course, or all semesters.
    print("\n==== Update Student ====")
    reg_no = input("Registration No: (0 to cancel) ").strip().upper()
    if (reg_no == '0'):
        print("Cancelled")
        return
    is_found = False
    update_index = 0
    for i in range(len(reg_nos)):
        if (reg_nos[i] == reg_no):
            is_found = True
            update_index = i
            break
    
    if (is_found == True):
        print("\nUpdating " + names[update_index] + " (" + reg_nos[update_index] + ")")
        print("1. Change name")
        print("2. Change registration number")
        print("3. Change marks of one course")
        print("4. Re-enter all semesters and courses")
        choose = 0
        while(choose > 4 or choose < 1):
            try:
                choose = int(input("Choose (1-4): "))
                if (choose > 4 or choose < 1):
                    print("Error: Choose must be 1 to 4")
            except ValueError:
                print("Invalid Input: Enter Number, Not string / character")

        if (choose == 1):
            name = read_name()
            names[update_index] = name
            print("Name Change Successfully")

        elif (choose == 2):
            reg_no = read_reg_no()
            if reg_no in reg_nos:
                print("Error: this registration number already exists.")
                return
            reg_nos[update_index] = reg_no
            print("Reg No Change Successfully")


        elif (choose == 3):
            semster = 0
            while (semster > len(records[update_index]) or semster < 1):
                try:
                    semster = int(input(f"Semster (1-{len(records[update_index])}): "))
                    if (semster > len(records[update_index]) or semster < 1):
                        print(f"Error: Choose must be 1 to {len(records[update_index])}")
                except ValueError:
                    print("Invalid Input: Enter Number, Not string / character")
            for i in range(len(records[update_index][semster - 1])):
                print(f"{i+1}. {records[update_index][semster - 1][i][0]}  (Marks: {records[update_index][semster - 1][i][2]})")

            course = 0
            while (course > len(records[update_index][semster - 1]) or course < 1):
                try:
                    course = int(input(f"Course (1-{len(records[update_index][semster - 1])}):"))
                    if (course > len(records[update_index][semster - 1]) or course < 1):
                        print(f"Error: Choose must be 1 to {len(records[update_index][semster - 1])}")
                except ValueError:
                    print("Invalid Input: Enter Number, Not string / character")
                
            marks = -1
            while (marks > 100 or marks < 0):
                try:
                    marks = int(input("New Marks (0-100):"))
                    if (marks > 100 or marks < 0):
                        print("Error: Choose must be 0 to 100")
                except ValueError:
                    print("Invalid Input: Enter Number, Not string / character")
            records[update_index][semster - 1][course - 1][2] = marks
            print("Marks change Successfully")

        elif (choose == 4):
            record = add_courses()
            records[update_index] = record
            print("All Semster and Courses Change Successfully")

    else:
        print(f"Error: no student found with registration number {reg_no}")

            
def delete_student():
    # Deletes one student (from all three lists) after asking for confirmation.
    print("\n==== Delete Student ====")
    reg_no = input("Registration No: (0 to cancel) ").strip().upper()
    if (reg_no == '0'):
        print("Cancelled")
        return
    is_found = False
    delete_index = 0
    for i in range(len(reg_nos)):
        if (reg_nos[i] == reg_no):
            is_found = True
            delete_index = i
            break
    if (is_found == True):
        flag = 0
        while (flag != 'y' and flag != 'n'):
            flag = input(f"Delete {names[delete_index]} {(reg_nos[delete_index])}? (y/n) ").lower()
            if (flag != 'y' and flag != 'n'):
                print("Error: Enter 'y' for yes and 'n' for no")
        if(flag == 'y'):
            name = names[delete_index]
            reg_nos.pop(delete_index)
            names.pop(delete_index)
            records.pop(delete_index)
            print(f"Student {name} Deleted")
        elif(flag == 'n'):
            print("Delete Cancelled")
    else:
        print(f"Error: no student found with registration number {reg_no}")


def print_transcript():
    # Prints the formatted transcript of one student with SGPA, CGPA and standing.
    print("\n==== Student Transcript ====")
    reg_no = input("Registration No: (0 to cancel) ").strip().upper()
    if (reg_no == '0'):
        print("Cancelled")
        return
    is_found = False
    student_index = 0
    for i in range(len(reg_nos)):
        if (reg_nos[i] == reg_no):
            is_found = True
            student_index = i
            break
    
    if (is_found == True):  
        print("="*70)
        print(" "*25 + "OFFICIAL TRANSCRIPT")
        print("="*70)
        print(f" Name\t\t\t: {names[student_index]}")
        print(f" Registration No\t: {reg_nos[student_index]}")
        print("-"*70)
        total_credits = 0
        for i in range(len(records[student_index])):
            student = records[student_index]
            print(f"\n Semster {i+1}")
            print("-"*70)
            print(f"|{'Name':<30}|{'Cr':^5}|{'Marks':^7}|{'Grade':^7}|{'GPA':^5}|{'Note':<9}|")
            print("-"*70)
            for j in range(len(student[i])):
                print(f"|{student[i][j][0]:<30}|", end="")
                print(f"{student[i][j][1]:^5}|", end="")
                print(f"{student[i][j][2]:^7}|", end="")
                print(f"{get_grade(student[i][j][2]):^7}|", end="")
                print(f"{grade_points(get_grade(student[i][j][2])):^5}|", end="")
                if (retaken_course(student, j, i)):
                    print(f"{'*Retaken':<9}|")
                else:
                    print(f"{'':<9}|")
                    total_credits = total_credits + student[i][j][1]
            print("-"*70)

            sgpa = semster_gpa(records)[student_index] 
            print(f" SGPA     :  {sgpa[i]}")
            if (i > 0):
                print(f" Standing :  {student_standing(sgpa[i], sgpa[i-1])}")
            else:
                print(f" Standing :  {student_standing(sgpa[i])}")    
            print("-"*70)

        if (len(sgpa) > 1):
            standing = student_standing(sgpa[len(sgpa)-1], sgpa[len(sgpa)-2])
        else:
            standing = student_standing(sgpa[len(sgpa)-1])
        print("="*70)
        print(f"Credit hours counted :  {total_credits}")
        print(f"CGPA                 :  {compute_cgpa(records)[student_index]}")
        print(f"Current standing     :  {standing}")
        if standing == "Probation":
            print("Note          : two consecutive low semesters found (probation rule)")
        elif (standing == "Warning"):
            print(f"Note          : last semesters have low SGPA < {LOW_GPA_LIMIT} (warning)")
        print("="*70)
        print(" *Retaken = failed course repeated later; old grade replaced in CGPA")
        print(f" Standing key: \"Dean's List\" >= {DEANS_LIST_GPA} , low GPA < {LOW_GPA_LIMIT}")
    else:
        print(f"Error: no student found with registration number {reg_no}")

def class_stats(cgpa):
    # Returns class average, highest index, lowest index and pass percentage.
    total = 0
    highest_index = 0
    lowest_index = 0
    pass_student = 0
    for i in range(len(cgpa)):
        total = total + cgpa[i]
        if (cgpa[i] > cgpa[highest_index]):
            highest_index = i
        if (cgpa[i] < cgpa[lowest_index]):
            lowest_index = i
        if (cgpa[i] >= LOW_GPA_LIMIT):
            pass_student = pass_student + 1
    return total / len(cgpa), highest_index, lowest_index, pass_student / len(cgpa) * 100

def class_report(rank = False):
    # Prints the class table, average, highest, lowest, pass percentage and the * histogram.
    if len(names) == 0:
        print("No students to report.")
        return
    if (rank == True):
        list_students("RANKED BY CGPA CLASS REPORT", True)
    elif (rank == False):
        list_students("CLASS REPORT")

    cgpa = compute_cgpa(records)
    class_average, highest_index, lowest_index, percentage = class_stats(cgpa)
    print(f" Class average CGPA : {class_average:.2f}")
    print(f" Highest CGPA       : {cgpa[highest_index]:.2f}  ({names[highest_index]})")
    print(f" Lowest CGPA        : {cgpa[lowest_index]:.2f}  ({names[lowest_index]})")
    print(f" Pass Percentage    : {percentage:.2f}%  (CGPA >= {LOW_GPA_LIMIT})")

    print("\n Grade distribution (each * = 1 course)")
    print("-"*73)
    GRADE_LABELS = ["A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D+", "D", "F"]
    counts = [0] * len(GRADE_LABELS)
    for i in range(len(records)):
        student = records[i]
        for j in range (len(student)):
            semster = student[j]
            for k in range(len(semster)):
                if (retaken_course(student, k, j)):
                    continue 
                grade = get_grade(semster[k][2])
                for g in range(len(GRADE_LABELS)):
                    if (GRADE_LABELS[g] == grade):
                        counts[g] = counts[g] + 1
    for i in range(len(GRADE_LABELS)):
        print(f" {GRADE_LABELS[i] :<3}| {'* ' * counts[i]} ({counts[i]})")
    print("="*73)  


def main():
    # Menu loop: runs until the user chooses Exit.
    running = True
    while (running):
        print(f"\n{'=' * 46}\n   STUDENT TRANSCRIPT AND GPA MANAGEMENT SYSTEM\n{'=' * 46}")
        print("1. Add student")
        print("2. View all students")
        print("3. Search students")
        print("4. Update student")
        print("5. Delete student")
        print("6. Print student transcript")
        print("7. Class report")
        print("8. Sorted class report")
        print("9. Exit") 
        print("-" * 46)

        try:
            choice = int(input("Enter your Choice(1-9): "))
        except ValueError:
            print("Error: Enter number, not string/character")
            continue

        if (choice == 1):
            add_student()
        elif (choice == 2):
            list_students()
        elif (choice == 3):
            search_student()
        elif (choice == 4):
            update_student()
        elif (choice == 5):
            delete_student()
        elif choice == 6:
            print_transcript()
        elif (choice == 7):
            class_report()
        elif (choice == 8):
            class_report(True)
        elif (choice == 9):
            print("\nThank you for using the system. Goodbye!")
            running = False
        else:
            print("Error: number must be between 1 and 9")

# Program execution start here
main()