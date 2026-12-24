import math

# 1. Declare your age as an integer variable
age = 18

# 2. Declare your height as a float variable
height = 5.4

# 3. Declare a variable that stores a complex number
complex_num = 3 + 4j

# 4. Calculate the area of a triangle from user input
base = float(input("Enter base: "))
tri_height = float(input("Enter height: "))
area_triangle = 0.5 * base * tri_height
print(f"The area of the triangle is {area_triangle:g}")

# 5. Calculate the perimeter of a triangle from user input
side_a = float(input("Enter side a: "))
side_b = float(input("Enter side b: "))
side_c = float(input("Enter side c: "))
perimeter_triangle = side_a + side_b + side_c
print(f"The perimeter of the triangle is {perimeter_triangle:g}")

# 6. Calculate area and perimeter of a rectangle from user input
length = float(input("Enter length: "))
width = float(input("Enter width: "))
area_rect = length * width
perimeter_rect = 2 * (length + width)
print(f"Rectangle area: {area_rect:g}, perimeter: {perimeter_rect:g}")

# 7. Calculate area and circumference of a circle (pi = 3.14)
pi = 3.14
radius = float(input("Enter radius: "))
area_circle = pi * radius * radius
circumference = 2 * pi * radius
print(f"Circle area: {area_circle}, circumference: {circumference}")

# 8. Slope, x-intercept, and y-intercept of y = 2x - 2
# In y = mx + c: m = 2, c = -2
slope_8 = 2
y_intercept = -2
x_intercept = (0 - y_intercept) / slope_8  # Set y = 0 -> 0 = 2x - 2
print(f"Task 8 -> Slope: {slope_8}, x-intercept: ({x_intercept:g}, 0), y-intercept: (0, {y_intercept})")

# 9. Slope and Euclidean distance between (2, 2) and (6, 10)
x1, y1 = 2, 2
x2, y2 = 6, 10
slope_9 = (y2 - y1) / (x2 - x1)
distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
print(f"Task 9 -> Slope: {slope_9:g}, Euclidean distance: {distance:.2f}")

# 10. Compare the slopes in tasks 8 and 9
print("Are slopes equal?", slope_8 == slope_9)
print("Slope 8 > Slope 9?", slope_8 > slope_9)
print("Slope 8 < Slope 9?", slope_8 < slope_9)

# 11. Calculate y = x^2 + 6x + 9 and find where y = 0
for x in range(-6, 3):
    y = x**2 + 6 * x + 9
    print(f"x = {x}, y = {y}")
# y is 0 when x = -3

# 12. Length of 'python' and 'dragon' with a falsy comparison
print("len('python') != len('dragon'):", len("python") != len("dragon"))

# 13. Use 'and' to check if 'on' is in both 'python' and 'dragon'
print("'on' in both?", "on" in "python" and "on" in "dragon")

# 14. Use 'in' to check if 'jargon' is in the sentence
sentence = "I hope this course is not full of jargon."
print("'jargon' in sentence?", "jargon" in sentence)

# 15. Check: There is no 'on' in both dragon and python
print("No 'on' in both?", "on" not in "dragon" and "on" not in "python")

# 16. Length of 'python' -> float -> string
python_len = len("python")
python_len_float = float(python_len)
python_len_str = str(python_len_float)
print(python_len_str, type(python_len_str))

# 17. Check if a number is even
number = int(input("Enter a number to check if it is even: "))
is_even = number % 2 == 0
print(f"Is {number} even? {is_even}")

# 18. Check if floor division of 7 by 3 equals int(2.7)
print("7 // 3 == int(2.7):", 7 // 3 == int(2.7))

# 19. Check if type('10') equals type(10)
print("type('10') == type(10):", type("10") == type(10))

# 20. Check if int('9.8') equals 10
# Note: int('9.8') raises a ValueError directly because '9.8' is a float string.
# Converting to float first avoids crashing the script:
print("int(float('9.8')) == 10:", int(float("9.8")) == 10)

# 21. Calculate weekly pay from hours and rate per hour
hours = float(input("Enter hours: "))
rate = float(input("Enter rate per hour: "))
weekly_earning = hours * rate
print(f"Your weekly earning is {weekly_earning:g}")

# 22. Calculate seconds lived from number of years
years = int(input("Enter number of years you have lived: "))
seconds_per_year = 365 * 24 * 60 * 60
total_seconds = years * seconds_per_year
print(f"You have lived for {total_seconds} seconds.")

# 23. Display the table
for i in range(1, 6):
    print(i, 1, i, i**2, i**3)