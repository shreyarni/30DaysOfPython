# Day 2: 30 Days of python programming

#LEVEL 1
# 3. Declare a first name variable and assign a value to it
first_name = 'Shreya'

# 4. Declare a last name variable and assign a value to it
last_name = 'Rani'

# 5. Declare a full name variable and assign a value to it
full_name = first_name + ' ' + last_name

# 6. Declare a country variable and assign a value to it
country = 'India'

# 7. Declare a city variable and assign a value to it
city = 'Noida'

# 8. Declare an age variable and assign a value to it
age = 18

# 9. Declare a year variable and assign a value to it
year = 2026

# 10. Declare a variable is_married and assign a value to it
is_married = False

# 11. Declare a variable is_true and assign a value to it
is_true = True

# 12. Declare a variable is_light_on and assign a value to it
is_light_on = True

# 13. Declare multiple variables on one line
favorite_color, hobby, is_student = 'Blue', 'Coding', True

# LEVEL 2
import math

# Exercises: Level 2

# 1. Check the data type of all your variables using type() built-in function
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(favorite_color))
print(type(hobby))
print(type(is_student))

# 2. Using the len() built-in function, find the length of your first name
print('Length of first name:', len(first_name))

# 3. Compare the length of your first name and your last name
print('Length of last name:', len(last_name))
print('Is first name longer than last name?', len(first_name) > len(last_name))
print('Difference in length:', abs(len(first_name) - len(last_name)))

# 4. Declare 5 as num_one and 4 as num_two
num_one = 5
num_two = 4

# 5. Add num_one and num_two and assign the value to a variable total
total = num_one + num_two
print('Total:', total)

# 6. Subtract num_two from num_one and assign the value to a variable diff
diff = num_one - num_two
print('Difference:', diff)

# 7. Multiply num_two and num_one and assign the value to a variable product
product = num_two * num_one
print('Product:', product)

# 8. Divide num_one by num_two and assign the value to a variable division
division = num_one / num_two
print('Division:', division)

# 9. Use modulus division to find num_two divided by num_one and assign the value to a variable remainder
remainder = num_two % num_one
print('Remainder:', remainder)

# 10. Calculate num_one to the power of num_two and assign the value to a variable exp
exp = num_one ** num_two
print('Exponent:', exp)

# 11. Find floor division of num_one by num_two and assign the value to a variable floor_division
floor_division = num_one // num_two
print('Floor Division:', floor_division)

# 12. The radius of a circle is 30 meters.
radius = 30

# i. Calculate the area of a circle and assign the value to area_of_circle
area_of_circle = math.pi * (radius ** 2)
print('Area of circle:', area_of_circle)

# ii. Calculate the circumference of a circle and assign the value to circum_of_circle
circum_of_circle = 2 * math.pi * radius
print('Circumference of circle:', circum_of_circle)

# iii. Take radius as user input and calculate the area.
user_radius = float(input('Enter the radius of the circle: '))
user_area = math.pi * (user_radius ** 2)
print('Area of circle with your radius:', user_area)

# 13. Use the built-in input function to get first name, last name, country and age from a user
first_name = input('Enter your first name: ')
last_name = input('Enter your last name: ')
country = input('Enter your country: ')
age = input('Enter your age: ')
print(first_name, last_name, country, age)

# 14. Run help('keywords') to check for the Python reserved words or keywords
help('keywords')