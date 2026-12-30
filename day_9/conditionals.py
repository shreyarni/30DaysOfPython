# Exercises: Level 1

# 1. Driving Age Check
age = int(input("Enter your age: "))

if age >= 18:
    print("You are old enough to learn to drive.")
else:
    years_left = 18 - age
    noun = "year" if years_left == 1 else "years"
    print(f"You need {years_left} more {noun} to learn to drive.")

# 2. Compare my_age and your_age
my_age = 25
your_age = int(input("Enter your age: "))

if your_age > my_age:
    diff = your_age - my_age
    noun = "year" if diff == 1 else "years"
    print(f"You are {diff} {noun} older than me.")
elif your_age < my_age:
    diff = my_age - your_age
    noun = "year" if diff == 1 else "years"
    print(f"I am {diff} {noun} older than you.")
else:
    print("We are the same age.")

# 3. Compare Two Numbers
a = float(input("Enter number one: "))
b = float(input("Enter number two: "))

if a > b:
    print(f"{a} is greater than {b}")
elif a < b:
    print(f"{a} is smaller than {b}")
else:
    print(f"{a} is equal to {b}")

# Exercises: Level 2

# 1. Student Grade Calculator
score = float(input("Enter your score (0-100): "))

if 90 <= score <= 100:
    print("Grade: A")
elif 80 <= score <= 89:
    print("Grade: B")
elif 70 <= score <= 79:
    print("Grade: C")
elif 60 <= score <= 69:
    print("Grade: D")
elif 0 <= score <= 59:
    print("Grade: F")
else:
    print("Invalid score.")

# 2. Season From Month
month = input("Enter a month: ").strip().capitalize()

if month in ("September", "October", "November"):
    print("The season is Autumn.")
elif month in ("December", "January", "February"):
    print("The season is Winter.")
elif month in ("March", "April", "May"):
    print("The season is Spring.")
elif month in ("June", "July", "August"):
    print("The season is Summer.")
else:
    print("Invalid month.")

# 3. Check & Add Fruit
fruits = ["banana", "orange", "mango", "lemon"]
fruit = input("Enter a fruit: ").strip().lower()

if fruit not in fruits:
    fruits.append(fruit)
    print(fruits)
else:
    print("That fruit already exist in the list")

# Exercises: Level 3

# 1. person Dictionary Checks
person = {
    "first_name": "Asabeneh",
    "last_name": "Yetayeh",
    "age": 250,
    "country": "Finland",
    "is_married": True,
    "skills": ["JavaScript", "React", "Node", "MongoDB", "Python"],
    "address": {
        "street": "Space street",
        "zipcode": "02210",
    },
}

# 1. Middle skill if 'skills' exists
if "skills" in person and person["skills"]:
    middle_index = len(person["skills"]) // 2
    print("Middle skill:", person["skills"][middle_index])

# 2. Check for 'Python' skill if 'skills' exists
if "skills" in person:
    has_python = "Python" in person["skills"]
    print("Has Python skill:", has_python)

# 3. Developer title checks
skills_set = set(person.get("skills", []))

if skills_set == {"JavaScript", "React"}:
    print("He is a front end developer")
elif {"Node", "Python", "MongoDB"}.issubset(skills_set):
    print("He is a backend developer")
elif {"React", "Node", "MongoDB"}.issubset(skills_set):
    print("He is a fullstack developer")
else:
    print("unknown title")

# 4. Marital status and country check
if person.get("is_married") and person.get("country") == "Finland":
    full_name = f"{person['first_name']} {person['last_name']}"
    print(f"{full_name} lives in {person['country']}. He is married.")