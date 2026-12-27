# name = input("Enter your name: ")
# print("Hello", name)
# age = input("Enter your age: ")
# print(type(age))
# age = int(input("Enter your age: "))
# future_age = age + 10
# print(type(age))
# print(future_age)
#
# name = "Rishabh"
# age = 30
#
# print(f"My name is {name} and my age is {age}")
# print(f"After 10 years I will be {age + 10}")
# each_person_pay = 704.375
# print(f"Each person pays: ₹{each_person_pay:.2f}")
#
# Challenge 4 — Build an interactive salary calculator


name = input("Enter your name: ")  # Rishabh
monthly_salary = float(input("Enter your monthly salary: "))  # 500
bonus_percentage = float(input("Enter bonus percentage: "))  # 10
tax_percentage = float(input("Enter tax percentage: "))  # 15

annual_salary = monthly_salary * 12  # 6000
total_bonus = annual_salary * (bonus_percentage / 100)  # 600
gross_ammount = annual_salary + total_bonus  # 6600
tax_deduction = gross_ammount * (tax_percentage / 100)  # 990
final_annual_salary = gross_ammount - tax_deduction  # 5610
final_monthly_salary = final_annual_salary / 12  # 467.5

print(f"Employee: {name}")
print(f"Annual salary: {annual_salary:,.2f}")
print(f"Bonus amount: {total_bonus}")
print(f"Gross income: {gross_ammount}")
print(f"Tax amount: {tax_deduction}")
print(f"Net annual income: {final_annual_salary}")
print(f"Monthly take-home: {final_monthly_salary}")
