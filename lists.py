# 1. Declare an empty list
empty_list = []

# 2. Declare a list with more than 5 items
fruits = ['banana', 'orange', 'mango', 'lemon', 'apple', 'grape']

# 3. Find the length of your list
print("Length of fruits:", len(fruits))

# 4. Get the first item, the middle item and the last item of the list
first_item = fruits[0]
middle_item = fruits[len(fruits) // 2]
last_item = fruits[-1]
print("First:", first_item, "| Middle:", middle_item, "| Last:", last_item)

# 5. Declare a list called mixed_data_types (name, age, height, marital status, address)
mixed_data_types = ['Alex', 20, 1.75, 'Single', 'Noida, India']
print("Mixed data types:", mixed_data_types)

# 6. Declare a list variable named it_companies
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

# 7. Print the list using print()
print("IT Companies:", it_companies)

# 8. Print the number of companies in the list
print("Number of companies:", len(it_companies))

# 9. Print the first, middle and last company
print("First:", it_companies[0])
print("Middle:", it_companies[len(it_companies) // 2])
print("Last:", it_companies[-1])

# 10. Print the list after modifying one of the companies
it_companies[0] = 'Meta'
print("After modifying:", it_companies)

# 11. Add an IT company to it_companies
it_companies.append('Infosys')
print("After appending:", it_companies)

# 12. Insert an IT company in the middle of the companies list
middle_index = len(it_companies) // 2
it_companies.insert(middle_index, 'TCS')
print("After inserting in middle:", it_companies)

# 13. Change one of the it_companies names to uppercase (IBM excluded!)
it_companies[1] = it_companies[1].upper()  # 'GOOGLE'
print("After uppercasing one:", it_companies)

# 14. Join the it_companies with a string '#;  '
joined_companies = '#;  '.join(it_companies)
print("Joined:", joined_companies)

# 15. Check if a certain company exists in the it_companies list
print("Is Microsoft in list?", 'Microsoft' in it_companies)

# 16. Sort the list using sort() method
it_companies.sort()
print("Sorted:", it_companies)

# 17. Reverse the list in descending order using reverse() method
it_companies.reverse()
print("Reversed (descending):", it_companies)

# 18. Slice out the first 3 companies from the list
first_three = it_companies[:3]
print("First 3:", first_three)

# 19. Slice out the last 3 companies from the list
last_three = it_companies[-3:]
print("Last 3:", last_three)

# 20. Slice out the middle IT company or companies from the list
n = len(it_companies)
mid = n // 2
if n % 2 == 0:
    middle_companies = it_companies[mid - 1 : mid + 1]
else:
    middle_companies = it_companies[mid : mid + 1]
print("Middle company(ies):", middle_companies)

# 21. Remove the first IT company from the list
it_companies.pop(0)
print("After removing first:", it_companies)

# 22. Remove the middle IT company or companies from the list
n = len(it_companies)
mid = n // 2
if n % 2 == 0:
    del it_companies[mid - 1 : mid + 1]
else:
    del it_companies[mid]
print("After removing middle:", it_companies)

# 23. Remove the last IT company from the list
it_companies.pop()
print("After removing last:", it_companies)

# 24. Remove all IT companies from the list
it_companies.clear()
print("After clearing:", it_companies)

# 25. Destroy the IT companies list
del it_companies

# 26. Join the following lists
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node', 'Express', 'MongoDB']
joined_stack = front_end + back_end
print("Joined stack:", joined_stack)

# 27. Copy the joined list to full_stack, then insert Python and SQL after Redux
full_stack = joined_stack.copy()
redux_index = full_stack.index('Redux')
full_stack.insert(redux_index + 1, 'Python')
full_stack.insert(redux_index + 2, 'SQL')
print("Full stack:", full_stack)


# 1. Student ages analysis
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

# - Sort the list and find the min and max age
ages.sort()
min_age = min(ages)
max_age = max(ages)
print("Sorted ages:", ages)
print("Min age:", min_age, "| Max age:", max_age)

# - Add the min age and the max age again to the list
ages.append(min_age)
ages.append(max_age)
ages.sort()
print("After adding min and max again:", ages)

# - Find the median age
n = len(ages)
mid = n // 2
if n % 2 == 0:
    median_age = (ages[mid - 1] + ages[mid]) / 2
else:
    median_age = ages[mid]
print("Median age:", median_age)

# - Find the average age
average_age = sum(ages) / len(ages)
print("Average age:", average_age)

# - Find the range of the ages (max minus min)
age_range = max_age - min_age
print("Range:", age_range)

# - Compare (min - average) and (max - average) using abs()
min_diff = abs(min_age - average_age)
max_diff = abs(max_age - average_age)
print("abs(min - average):", round(min_diff, 2))
print("abs(max - average):", round(max_diff, 2))
print("Are they equal?", min_diff == max_diff)


# 2. Find the middle country(ies) in the countries list
# Note: Replace this sample list with the full list from the linked countries file if running locally.
countries = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']

n = len(countries)
mid = n // 2
if n % 2 == 0:
    middle_countries = countries[mid - 1 : mid + 1]
else:
    middle_countries = [countries[mid]]
print("Middle country(ies):", middle_countries)


# 3. Divide the countries list into two equal lists (first half gets 1 more if odd)
split_index = (len(countries) + 1) // 2
first_half = countries[:split_index]
second_half = countries[split_index:]
print("First half:", first_half)
print("Second half:", second_half)


# 4. Unpack the first three countries and the rest as scandic countries
country_list = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
china, russia, usa, *scandic = country_list
print("First three:", china, russia, usa)
print("Scandic countries:", scandic)