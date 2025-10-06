# program the accepts the marks of the student 
marks = float(input("Enter the student's marks: "))

if marks >= 90:
    grade = 'A'
elif marks >= 75:
    grade = 'B'
elif marks >= 60:
    grade = 'C'
elif marks >= 40:
    grade = 'D'
else:
    grade = 'Fail'

print("Grade:", grade)