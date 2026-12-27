# Day 3: 30 Days of python programming

age = 18
height = 169.5
comp = (2 + 1j)

# Calculating area of triangle
base = float(input("Enter base: "))
height = float(input("Enter height: "))
print("Area of the triangle is", 0.5 * base * height)

# Calculating perimeter of triangle
a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))
print("Perimeter of triangle is", a + b + c)

# Calculating area and perimeter of rectangle
length = float(input("Enter length: "))
width = float(input("Enter width: "))
print("Area of the rectangle is", length * width)
print("Perimeter of the rectangle is", 2 * (length + width))

# Calculating area and circumference of circle
radius = float(input("Enter radius: "))
print("Area of the circle is", 3.14 * radius ** 2)
print("Circumference of the circle is", 2 * 3.14 * radius)

# Calculate the slope, x-intercept and y-intercept
# In y = mx + c: m = 2, c = -2
slope1 = 2
y_intercept = -2
x_intercept = (0 - y_intercept) / slope1
print(f"Slope: {slope1}, x-intercept: ({x_intercept:g}, 0), y-intercept: (0, {y_intercept})")

# Calculate the slope between two points (2, 2) and (6, 10)
x1, y1 = 2, 2
x2, y2 = 6, 10
slope2 = (y2 - y1) / (x2 - x1)
euclidean_dist = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5   
print("Slope between points (2, 2) and (6, 10):", slope2)
print("Euclidean distance between points (2, 2) and (6, 10):", euclidean_dist)

# 10. Compare the slopes in tasks 8 and 9
print("Are slopes equal?", slope1 == slope2)
print("Is Slope 8 > Slope 9?", slope1 > slope2)
print("Is Slope 8 < Slope 9?", slope1 < slope2)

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