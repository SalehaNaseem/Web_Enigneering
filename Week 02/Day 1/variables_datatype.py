age = 25
quantity = 10
price = 19.99
temperature = 98.6
first_name = "John"
last_name = "Doe"
is_student = True
has_paid = False

print(f"Integer: {age}, Type: {type(age)}")
print(f"Float: {price}, Type: {type(price)}")
print(f"String: {first_name}, Type: {type(first_name)}")
print(f"Boolean: {is_student}, Type: {type(is_student)}")

total_cost = price + 5.50
print(f"Addition (Numbers): {price} + 5.50 = {total_cost}")

total_items = quantity * 3
print(f"Multiplication (Numbers): {quantity} * 3 = {total_items}")

full_name = first_name + " " + last_name
print(f"Addition (Strings): {first_name} + ' ' + {last_name} = {full_name}")

divider = "-" * 40
print(divider)

input_name = input("Enter your name: ")
input_age = input("Enter your age: ")
input_height = input("Enter your height in feet: ")
input_is_student = input("Are you a student? (True/False): ")

age_as_int = int(input_age)
height_as_float = float(input_height)
age_as_str = str(age_as_int)
is_student_bool = input_is_student == "True"

print(f"Name: {input_name}, Type: {type(input_name)}")
print(f"Age string: {input_age}, Type: {type(input_age)}")
print(f"Age integer: {age_as_int}, Type: {type(age_as_int)}")
print(f"Height float: {height_as_float}, Type: {type(height_as_float)}")
print(f"Age as string: {age_as_str}, Type: {type(age_as_str)}")
print(f"Is student boolean: {is_student_bool}, Type: {type(is_student_bool)}")

zero_int = 0
one_int = 1
empty_str = ""
print(f"bool(0): {bool(zero_int)}, bool(1): {bool(one_int)}")
print(f"bool('Hello'): {bool('Hello')}, bool(''): {bool(empty_str)}")

next_year_age = age_as_int + 1
print(f"Next year you will be {next_year_age} years old.")
print(divider)

my_string = "hello python"
print(f"Length: {len(my_string)}")
print(f"First character: {my_string[0]}") 
print(f"Last character: {my_string[-1]}")
print(f"First 5 chars: {my_string[0:5]}")
print(f"Reverse string: {my_string[::-1]}")

str1 = "Hello"
str2 = "World"
combined = str1 + " " + str2
print(f"Concatenation (+): {combined}")

repeated = "Ha" * 3
print(f"Repetition (*): {repeated}")

words = ["Python", "is", "fun"]
joined = " ".join(words)
print(f"Join method: {joined}")
print(divider)

text = "  Learn Python  "
print(f"Upper: {text.upper()}")
print(f"Lower: {text.lower()}")
print(f"Title: {text.title()}")
print(f"Capitalize: {text.capitalize()}")

print(f"Strip: '{text.strip()}'")
print(f"L-strip: '{text.lstrip()}'")
print(f"R-strip: '{text.rstrip()}'")

sentence = "I like apples. Apples are great."
print(f"Find 'apples': {sentence.find('apples')}")
print(f"Count 'apples': {sentence.lower().count('apples')}")
print(f"Replace: {sentence.replace('apples', 'oranges')}")

print(f"Is Alpha? {'Python'.isalpha()}")
print(f"Is Digit? {'123'.isdigit()}")
print(f"Starts with 'I'? {sentence.startswith('I')}")
print(f"Ends with '.'? {sentence.endswith('.')}")

csv_data = "apple,banana,cherry"
print(f"Split by comma: {csv_data.split(',')}")
print(divider)

print("Comma sep:", input_name, "is", age_as_int, "years old.")
print("2023", "10", "25", sep="-")
print("Old style: %s is %d years old and %.1f ft tall." % (input_name, age_as_int, height_as_float))
print("str.format(): {} is {} years old.".format(input_name, age_as_int))
print(f"f-string: {input_name} is {age_as_int} years old and {height_as_float} ft tall.")
print("This prints on line 1.", end=" ")
print("This continues on line 1.")
