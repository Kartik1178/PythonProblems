salary = int(input())
late_days = int(input())
absent_days = int(input())

deduction = 0

if late_days > 10:
    deduction += salary * 0.10
elif late_days > 5:
    deduction += salary * 0.05

if absent_days > 2:
    deduction += salary * 0.05

final_salary = salary - deduction
print(int(final_salary))
