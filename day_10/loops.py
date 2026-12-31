# ==========================================
# Exercises: Level 1
# ==========================================

# 1. Iterate 0 to 10 using for and while loops
print("For loop (0 to 10):")
for i in range(11):
    print(i)

print("While loop (0 to 10):")
count = 0
while count <= 10:
    print(count)
    count += 1

# 2. Iterate 10 to 0 using for and while loops
print("For loop (10 to 0):")
for i in range(10, -1, -1):
    print(i)

print("While loop (10 to 0):")
count = 10
while count >= 0:
    print(count)
    count -= 1

# 3. Triangle pattern using 7 calls to print()
for i in range(1, 8):
    print("#" * i)

# 4. Nested loop grid pattern (8x8 #)
for row in range(8):
    for col in range(8):
        print("#", end=" ")
    print()

# 5. Multiplication pattern (0 x 0 = 0 to 10 x 10 = 100)
for i in range(11):
    print(f"{i} x {i} = {i * i}")

# 6. Iterate through a list and print items
skills = ['Python', 'Numpy', 'Pandas', 'Django', 'Flask']
for skill in skills:
    print(skill)

# 7. Print only even numbers from 0 to 100
for i in range(0, 101, 2):
    print(i)

# 8. Print only odd numbers from 0 to 100
for i in range(1, 101, 2):
    print(i)


# ==========================================
# Exercises: Level 2
# ==========================================

# 1. Sum of all numbers from 0 to 100
total_sum = 0
for i in range(101):
    total_sum += i

print(f"The sum of all numbers is {total_sum}.")

# 2. Sum of all evens and sum of all odds from 0 to 100
even_sum = 0
odd_sum = 0

for i in range(101):
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i

print(f"The sum of all evens is {even_sum}. And the sum of all odds is {odd_sum}.")


# ==========================================
# Exercises: Level 3
# ==========================================

# Note: Ensure countries.py and countries_data.py are in the same directory
# (or update the import paths to match your data folder).

# 1. Extract all countries containing the word 'land'
from countries import countries

land_countries = []
for country in countries:
    if 'land' in country:
        land_countries.append(country)

print("Countries containing 'land':", land_countries)

# 2. Reverse a fruit list using a loop
fruits = ['banana', 'orange', 'mango', 'lemon']
reversed_fruits = []

for i in range(len(fruits) - 1, -1, -1):
    reversed_fruits.append(fruits[i])

print("Reversed fruits:", reversed_fruits)

# 3. Analyzing countries_data.py
from countries_data import countries_data

# 3.1 Total number of unique languages
all_languages = []
for country in countries_data:
    for language in country['languages']:
        all_languages.append(language)

unique_languages = set(all_languages)
print(f"Total number of unique languages: {len(unique_languages)}")

# 3.2 Ten most spoken languages
language_counts = {}
for language in all_languages:
    if language in language_counts:
        language_counts[language] += 1
    else:
        language_counts[language] = 1

sorted_languages = sorted(language_counts.items(), key=lambda x: x[1], reverse=True)
print("\nTop 10 most spoken languages:")
for lang, count in sorted_languages[:10]:
    print(f"{lang}: {count} countries")

# 3.3 Ten most populated countries
sorted_populations = sorted(countries_data, key=lambda x: x['population'], reverse=True)
print("\nTop 10 most populated countries:")
for country in sorted_populations[:10]:
    print(f"{country['name']}: {country['population']:,}")