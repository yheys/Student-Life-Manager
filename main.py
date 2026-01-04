student_name = input("Enter student name: ").strip()
monthly_budget = float(input("Enter total monthly budget: "))

total_grades = 0.0
all_subject = 0

print("\nEnter grades one by one. Type 'done' when finished.")
grade_input = input("Enter grade: ").strip().lower()
while grade_input != "done":
    grade = float(grade_input)
    total_grades += grade
    all_subject += 1
    grade_input = input("Enter grade: ").strip().lower()


def average(total, count):
    if count == 0:
        return 0
    return round(total / count, 2)


def performance(average):
    if average >= 90:
        return "Excellent"
    elif 70 <= average <= 89:
        return "Good"
    else:
        return "Needs Improvement"


def can_afford_expense(budget, cost):
    return budget >= cost



average_grade = average(total_grades, all_subject)
performances= performance(average_grade)

celebration_cost = float(input("\nEnter celebration meal cost: "))
affordable = can_afford_expense(monthly_budget, celebration_cost)



print(f"     STUDENT REPORT: {student_name.upper()}")
print(f"Total Subjects   : {all_subject}")
print(f"Average Grade    : {average_grade}")
print(f"Performance      : {performances}")

if affordable:
    print("Celebration Meal : Affordable.")
else:
    print("Celebration Meal : Not Affordable.")
