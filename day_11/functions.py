import math
from collections import Counter

# ==========================================
# Exercises: Level 1
# ==========================================

# 1. add_two_numbers
def add_two_numbers(a, b):
    return a + b

# 2. area_of_circle
def area_of_circle(r):
    return math.pi * r * r

# 3. add_all_nums (arbitrary args + type check)
def add_all_nums(*args):
    total = 0
    for item in args:
        if not isinstance(item, (int, float)) or isinstance(item, bool):
            return f"Invalid input: '{item}' is not a number."
        total += item
    return total

# 4. convert_celsius_to_fahrenheit
def convert_celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

# 5. check_season
def check_season(month):
    m = month.strip().lower()
    if m in {"december", "january", "february"}:
        return "Winter"
    if m in {"march", "april", "may"}:
        return "Spring"
    if m in {"june", "july", "august"}:
        return "Summer"
    if m in {"september", "october", "november"}:
        return "Autumn"
    return "Invalid month"

# 6. calculate_slope (two points (x1, y1), (x2, y2))
def calculate_slope(x1, y1, x2, y2):
    if x2 == x1:
        raise ValueError("Slope is undefined (vertical line).")
    return (y2 - y1) / (x2 - x1)

# 7. solve_quadratic_eqn: ax^2 + bx + c = 0
def solve_quadratic_eqn(a, b, c):
    if a == 0:
        raise ValueError("'a' cannot be 0 for a quadratic equation.")
    discriminant = b**2 - 4 * a * c
    if discriminant > 0:
        root1 = (-b + math.sqrt(discriminant)) / (2 * a)
        root2 = (-b - math.sqrt(discriminant)) / (2 * a)
        return (root1, root2)
    if discriminant == 0:
        root = -b / (2 * a)
        return (root,)
    real = -b / (2 * a)
    imag = math.sqrt(-discriminant) / (2 * a)
    return (complex(real, imag), complex(real, -imag))

# 8. print_list
def print_list(items):
    for item in items:
        print(item)

# 9. reverse_list (using loops)
def reverse_list(arr):
    reversed_arr = []
    for i in range(len(arr) - 1, -1, -1):
        reversed_arr.append(arr[i])
    return reversed_arr

# 10. capitalize_list_items
def capitalize_list_items(items):
    return [str(item).capitalize() for item in items]

# 11. add_item
def add_item(items, item):
    updated = items.copy()
    updated.append(item)
    return updated

# 12. remove_item
def remove_item(items, item):
    updated = items.copy()
    if item in updated:
        updated.remove(item)
    return updated

# 13. sum_of_numbers
def sum_of_numbers(n):
    total = 0
    for i in range(n + 1):
        total += i
    return total

# 14. sum_of_odds
def sum_of_odds(n):
    total = 0
    for i in range(n + 1):
        if i % 2 != 0:
            total += i
    return total

# 15. sum_of_even
def sum_of_even(n):
    total = 0
    for i in range(n + 1):
        if i % 2 == 0:
            total += i
    return total


# ==========================================
# Exercises: Level 2
# ==========================================

# 1. evens_and_odds
def evens_and_odds(n):
    if n < 0:
        raise ValueError("Enter a positive integer.")
    evens = 0
    odds = 0
    for i in range(n + 1):
        if i % 2 == 0:
            evens += 1
        else:
            odds += 1
    return f"The number of odds are {odds}.\nThe number of evens are {evens}."

# 2. factorial
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# 3. is_empty
def is_empty(value):
    return len(value) == 0

# List statistical functions
def calculate_mean(values):
    return sum(values) / len(values)

def calculate_median(values):
    sorted_vals = sorted(values)
    mid = len(sorted_vals) // 2
    if len(sorted_vals) % 2 == 0:
        return (sorted_vals[mid - 1] + sorted_vals[mid]) / 2
    return sorted_vals[mid]

def calculate_mode(values):
    counts = Counter(values)
    max_freq = max(counts.values())
    return [k for k, v in counts.items() if v == max_freq]

def calculate_range(values):
    return max(values) - min(values)

def calculate_variance(values):
    mean = calculate_mean(values)
    return sum((x - mean) ** 2 for x in values) / len(values)

def calculate_std(values):
    return math.sqrt(calculate_variance(values))


# ==========================================
# Exercises: Level 3
# ==========================================

# 1. is_prime
def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

# 2. are_all_items_unique
def are_all_items_unique(items):
    return len(items) == len(set(items))

# 3. are_same_type
def are_same_type(items):
    if not items:
        return True
    first_type = type(items[0])
    return all(type(item) is first_type for item in items)

# 4. is_valid_python_variable
def is_valid_python_variable(name):
    return isinstance(name, str) and name.isidentifier()

# 5. most_spoken_languages (from countries_data.py)
def most_spoken_languages(countries_data, top_n=10):
    language_counts = Counter()
    for country in countries_data:
        for language in country.get("languages", []):
            language_counts[language] += 1
    return [(count, lang) for lang, count in language_counts.most_common(top_n)]

# 6. most_populated_countries (from countries_data.py)
def most_populated_countries(countries_data, top_n=10):
    sorted_countries = sorted(
        countries_data,
        key=lambda c: c.get("population", 0),
        reverse=True,
    )
    return [
        {"country": c.get("name"), "population": c.get("population")}
        for c in sorted_countries[:top_n]
    ]


# ==========================================
# Quick Smoke Tests
# ==========================================
if __name__ == "__main__":
    print(add_two_numbers(3, 7))
    print(round(area_of_circle(5), 2))
    print(add_all_nums(1, 2, 3, 4))
    print(convert_celsius_to_fahrenheit(25))
    print(check_season("October"))
    print(calculate_slope(1, 2, 3, 6))
    print(solve_quadratic_eqn(1, -3, 2))
    print_list(["a", "b", "c"])
    print(reverse_list([1, 2, 3, 4, 5]))
    print(capitalize_list_items(["python", "sql"]))
    print(add_item(["a", "b"], "c"))
    print(remove_item(["a", "b", "c"], "b"))
    print(sum_of_numbers(10), sum_of_odds(10), sum_of_even(10))
    print(evens_and_odds(100))
    print(factorial(5))
    print(is_empty([]))
    nums = [10, 20, 20, 30, 40]
    print(calculate_mean(nums), calculate_median(nums), calculate_mode(nums))
    print(calculate_range(nums), round(calculate_variance(nums), 2), round(calculate_std(nums), 2))
    print(is_prime(29), are_all_items_unique([1, 2, 3]), are_same_type([1, 2, 3]))
    print(is_valid_python_variable("valid_var"), is_valid_python_variable("1st_var"))

    try:
        from countries_data import countries_data
        print(most_spoken_languages(countries_data, 10))
        print(most_populated_countries(countries_data, 10))
    except ImportError:
        print("countries_data.py not found in current path; skipping dataset helpers.")