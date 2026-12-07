# Grade checker
student = input("Students name: ") # The student name

# Get the input variables
course1_name = input("first course: ") # the course name
marks1 = int(input(f"Enter marks for {course1_name}: ")) # get the marks

if marks1 < 0 or marks1 > 100:
    print("Invalid input")
else:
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
marks2 = int(input(f"Enter marks for {course2_name}: ")) # get the marks

if marks2 < 0 or marks2 > 100:
    print("Invalid input")
else:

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
marks3 = int(input(f"Enter marks for {course3_name}: ")) # get the marks

if marks3 < 0 or marks3 > 100:
    print("Invalid input")
else:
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
  average_score = marks1 + marks2 + marks3 / 3

# pass_mark threshold
pass_mark = 50

print("average_score: ", average_score)

# Overall verdict
if average_score >= pass_mark:
    print("Overall verdict: Pass")
else:
    print("Overall verdict: Fail")
