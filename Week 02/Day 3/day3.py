print("Welcome Saleha to Week 2 Day 3 practice!")

saleha_list = ["Python", "SQL", "Django", 2024, True]
saleha_tuple = ("Saleha", 24, "Computer Science")

print("Saleha's List:", saleha_list)
print("Saleha's Tuple:", saleha_tuple)

print("First item in Saleha's list:", saleha_list[0])
print("Last item in Saleha's tuple:", saleha_tuple[-1])

for item in saleha_list:
    print(f"Saleha is practicing: {item}")

count = 0
while count < 3:
    print(f"Saleha's loop iteration: {count}")
    count += 1

saleha_name_input = input("Saleha, please enter your name: ")
saleha_age_input = input("Saleha, please enter your age: ")

print(f"Original Input Type: {type(saleha_age_input)}")

saleha_age_int = int(saleha_age_input)
saleha_height_float = float("5.6")

print(f"Saleha's Age (Integer): {saleha_age_int} | Type: {type(saleha_age_int)}")
print(f"Saleha's Height (Float): {saleha_height_float} | Type: {type(saleha_height_float)}")

saleha_age_string = str(saleha_age_int)
print(f"Saleha's Age (String): {saleha_age_string} | Type: {type(saleha_age_string)}")

next_year_age = saleha_age_int + 1
print(f"Next year, Saleha will be {next_year_age} years old.")

numbers_input = "10,20,30"
numbers_list = numbers_input.split(",")
converted_numbers = [int(num) for num in numbers_list]
print(f"Saleha's converted numbers list: {converted_numbers}")
