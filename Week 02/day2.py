print("Welcome Saleha to Week 2 Day 2 practice!")

def greet_saleha(name):
    return f"Hello, {name}! Welcome to functions."

def calculate_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

print(greet_saleha("Saleha"))

saleha_score = 85
saleha_grade = calculate_grade(saleha_score)
print(f"Saleha's score is {saleha_score}, so her grade is {saleha_grade}.")

is_raining = False
if is_raining:
    print("Saleha needs an umbrella.")
else:
    print("Saleha does not need an umbrella.")

print("Testing exception handling for Saleha.")

try:
    saleha_age_input = "abc"
    saleha_age = int(saleha_age_input)
    print(saleha_age)
except ValueError:
    print("Error: Saleha entered a non-numeric age.")

try:
    result = 100 / 0
except ZeroDivisionError:
    print("Error: Saleha cannot divide by zero.")

def safe_division(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero."

print(safe_division(10, 2))
print(safe_division(10, 0))
