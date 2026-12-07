# Grade checker
student = input("Students name: ") # The student name

# Get the input variables
course1_name = input("first course: ") # the course name
marks1 = float(input(f"Enter marks for {course1_name}: ")) # get the marks
 
#Putting a limit on the marks one can enter; between 0 and 100
while marks1 < 0 or marks1 > 100:
    print("Invalid input. Marks must be between 0 and 100")
    marks1 = float(input(f"Enter marks for {course1_name}: "))

# Grade evaluation
if marks1 >= 90 and marks1 <= 100:
    print("Grade A+: Pass")
elif marks1 >= 80 and marks1 < 90:
     print("Grade A: Pass")
elif marks1 >= 70 and marks1 < 80:
    print("Grade B: Pass")
elif marks1 >= 60 and marks1 < 70:
    print("Grade C: Pass")
elif marks1 >= 50 and marks1 < 60:
    print("Grade D: Pass")
else:
    print("Grade E: Fail")


course2_name = input("second course: ") # the course name
marks2 = float(input(f"Enter marks for {course2_name}: ")) # get the marks

#Putting a limit on the marks one can enter; between 0 and 100
while marks2 < 0 or marks2 > 100:
    print("Invalid input. Marks must be between 0 and 100")
    marks2 = float(input(f"Enter marks for {course2_name}: "))

# Grade evaluation
if marks2 >= 90 and marks2 <= 100:
    print("Grade A+: Pass")
elif marks2 >= 80 and marks2 < 90:
    print("Grade A: Pass")
elif marks2 >= 70 and marks2 < 80:
    print("Grade B: Pass")
elif marks2 >= 60 and marks2 < 70:
    print("Grade C: Pass")
elif marks2 >= 50 and marks2 < 60:
    print("Grade D: Pass")
else:
    print("Grade E: Fail")

course3_name = input("third course: ") # the course name
marks3 = float(input(f"Enter marks for {course3_name}: ")) # get the marks

# Putting the limit on the marks one can enter;between 0 and 100
while marks3 < 0 or marks3 > 100:
    print("Invalid input. Marks must be between 0 and 100")
    marks3 = float(input(f"Enter marks for {course3_name}: "))

# Grade evaluation
if marks3 >= 90 and marks3 <= 100:
    print("Grade A+: Pass")
elif marks3>= 80 and marks3 < 90:
    print("Grade A: Pass")
elif marks3 >= 70 and marks3 < 80:
    print("Grade B: Pass")
elif marks3 >= 60 and marks3 < 70:
    print("Grade C: Pass")
elif marks3 >= 50 and marks3 < 60:
    print("Grade D: Pass")
else:
    print("Grade E: Fail")


# Calculate the average score
average_score = (marks1 + marks2 + marks3) / 3

# pass_mark threshold
pass_mark = 50

print("Average: ", average_score)

# Overall verdict
if average_score >= pass_mark:
    print("Overall verdict: Pass")
else:
    print("Overall verdict: Fail")
