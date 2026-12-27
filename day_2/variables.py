# Day 2: 30 Days of python programming

# LEVEL 1 : Variable Declaration

first_name = 'shreya'
last_name = 'rani'
full_name = first_name + ' ' + last_name
country = 'India'
city = 'Noida'
age = 18
year = 2026
is_married = False
is_true = True
is_light_on = True
fav_food, fav_colour, is_student = 'taco', 'purple', True

# LEVEL 2 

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
print(type(fav_food))
print(type(fav_colour))
print(type(is_student))

print("\n")

print ("Length of first name:", len(first_name))
print("Length of last name:", len(last_name))
print("Is the first name longer than the last name?", len(first_name) > len(last_name))
print("Difference in length:", abs(len(first_name) - len(last_name)))

print("\n")
       
num_one = 5
num_two = 4
total = num_one + num_two
diff = num_one - num_two
product = num_one * num_two
division = num_one / num_two
remainder = num_two % num_one
exp = num_one ** num_two
floor_division = num_one // num_two

radius = 30
area_of_circle = 3.14 * (radius **2)
print('Area of circle:', area_of_circle)
circum_of_circle = 2 * 3.14 * radius
print('Circumference of circle:', circum_of_circle)

print("\n")

user_radius = float(input('Enter the radius of the circle: '))
user_area = 3.14 * (user_radius ** 2)
print('Area of circle with your radius:', user_area)

print("\n")

first_name = input('Enter your first name: ')
last_name = input('Enter your last name: ')
country = input('Enter your country: ')
age = input('Enter your age: ')
print(first_name, last_name, country, age)

print("\n")

help('keywords')