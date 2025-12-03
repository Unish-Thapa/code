age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ")
days = int(input("Enter number of days worked: "))

if age >= 18 and age < 30:
    if gender == "M":
        wage_per_day = 700
    else:
        wage_per_day = 750
else:
    if age >= 30 and age <= 40:
        if gender == "M":
            wage_per_day = 800
        else:
            wage_per_day = 850
    else:
        wage_per_day = 0  # Not eligible

total_wage = wage_per_day * days

if total_wage > 0:
    print("Total wages:", total_wage)
else:
    print("Not eligible for wages.")
