# Ask the user for personal information

first_name = input("Enter your first name: ")

age = int(input("Enter your age: "))

city = input("Enter your city: ")

weight = float(input("Enter your weight in kg: "))

height = float(input("Enter your height in meters: "))

print("\nThank you for providing your information!")
print(f"Name: {first_name}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Weight: {weight} kg")
print(f"Height: {height} m")    



# # Constants

# FIVE_YEARS = 5
# TEN_YEARS = 10

# # Calculate future age

# age_in_5_years = age + FIVE_YEARS

# age_in_10_years = age + TEN_YEARS

# print("Age in 5 years:", age_in_5_years)

# print("Age in 10 years:", age_in_10_years)



# print("========== PERSONAL INFORMATION ==========")

# print("First Name:", first_name)
# print("Current Age:", age)
# print("City:", city)
# print("Weight:", weight, "kg")
# print("Height:", height, "meters")

# print("------------------------------------------")

# print("Age in 5 years:", age_in_5_years)

# print("==========================================")







# # Ask the user for two numbers

# number_one = float(input("Enter the first number: "))

# number_two = float(input("Enter the second number: "))

# # Mathematical operations

# addition = number_one + number_two

# subtraction = number_one - number_two

# multiplication = number_one * number_two

# if number_two != 0:
#     division = number_one / number_two
#     remainder = number_one % number_two

#     print("Division:", division)
#     print("Remainder:", remainder)
# else:
#     print("Division is impossible by zero.")

# print("Addition:", addition)

# print("Subtraction:", subtraction)

# print("Multiplication:", multiplication)




# # Check the types of personal information

# print("========== DATA TYPES ==========")

# print("First name type:", type(first_name))

# print("Age type:", type(age))

# print("City type:", type(city))

# print("Weight type:", type(weight))

# print("Height type:", type(height))

# print("Age in 5 years type:", type(age_in_5_years))

# print("Number one type:", type(number_one))

# print("Addition result type:", type(addition))





# # ======================================
# # PERSONAL INFORMATION CALCULATOR
# # ======================================

# # Constants
# FIVE_YEARS = 5
# TEN_YEARS = 10

# # 1. Get Personal Information

# print("\n===== USER INFORMATION =====")

# first_name = input("Enter your first name: ")
# age = int(input("Enter your age: "))
# city = input("Enter your city: ")
# weight = float(input("Enter your weight (kg): "))
# height = float(input("Enter your height (meters): "))

# # 2. Age Calculator

# age_in_5_years = age + FIVE_YEARS
# age_in_10_years = age + TEN_YEARS

# # 3. Personal Information Summary

# print("\n===== PERSONAL SUMMARY =====")

# print("Name:", first_name)
# print("Age:", age)
# print("City:", city)
# print("Weight:", weight, "kg")
# print("Height:", height, "m")
# print("Age in 5 years:", age_in_5_years)
# print("Age in 10 years:", age_in_10_years)

# # 4. Mathematical Calculator

# print("\n===== MATHEMATICAL CALCULATOR =====")

# number_one = float(input("Enter first number: "))
# number_two = float(input("Enter second number: "))

# addition = number_one + number_two
# subtraction = number_one - number_two
# multiplication = number_one * number_two

# print("Addition:", addition)
# print("Subtraction:", subtraction)
# print("Multiplication:", multiplication)

# if number_two != 0:
#     print("Division:", number_one / number_two)
#     print("Remainder:", number_one % number_two)
# else:
#     print("Cannot divide by zero.")

# # 5. Data Type Verification

# print("\n===== DATA TYPE VERIFICATION =====")

# print("First name:", type(first_name))
# print("Age:", type(age))
# print("Weight:", type(weight))
# print("Height:", type(height))
# print("Addition:", type(addition))

# print("\n===== END OF PROGRAM =====")