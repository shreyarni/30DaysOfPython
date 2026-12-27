# Exercises: Level 1

# 1. Create an empty tuple
empty_tuple = ()
# Alternative: empty_tuple = tuple()

# 2. Create a tuple containing names of your sisters and your brothers
sisters = ('Emma', 'Sophia')
brothers = ('Liam', 'Noah')

# 3. Join brothers and sisters tuples and assign it to siblings
siblings = brothers + sisters
print("Siblings:", siblings)

# 4. How many siblings do you have?
num_siblings = len(siblings)
print("Number of siblings:", num_siblings)

# 5. Modify the siblings tuple and add the name of your father and mother and assign it to family_members
# Since tuples are immutable, we convert to a list, add parents, and convert back to a tuple
family_list = list(siblings)
family_list.extend(['Robert', 'Linda'])  # Father and Mother
family_members = tuple(family_list)
print("Family members:", family_members)


# Exercises: Level 2

# 1. Unpack siblings and parents from family_members
*unpacked_siblings, father, mother = family_members
print("\nUnpacked siblings:", unpacked_siblings)
print("Parents:", father, "and", mother)

# 2. Create fruits, vegetables and animal products tuples.
# Join the three tuples and assign it to a variable called food_stuff_tp.
fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot')
animal_products = ('milk', 'meat', 'butter', 'yogurt')

food_stuff_tp = fruits + vegetables + animal_products
print("\nFood stuff (tuple):", food_stuff_tp)

# 3. Change the food_stuff_tp tuple to a food_stuff_lt list
food_stuff_lt = list(food_stuff_tp)
print("Food stuff (list):", food_stuff_lt)

# 4. Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list
length = len(food_stuff_lt)
mid = length // 2
if length % 2 == 0:
    middle_items = food_stuff_lt[mid - 1 : mid + 1]
else:
    middle_items = food_stuff_lt[mid : mid + 1]
print("Middle item(s):", middle_items)

# 5. Slice out the first three items and the last three items from food_stuff_lt list
first_three = food_stuff_lt[:3]
last_three = food_stuff_lt[-3:]
print("First three items:", first_three)
print("Last three items:", last_three)

# 6. Delete the food_stuff_tp tuple completely
del food_stuff_tp
# Note: Trying to print(food_stuff_tp) now will raise a NameError

# 7. Check if an item exists in tuple:
nordic_countries = ('Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden')

# - Check if 'Estonia' is a nordic country
print("\nIs 'Estonia' a nordic country?", 'Estonia' in nordic_countries)

# - Check if 'Iceland' is a nordic country
print("Is 'Iceland' a nordic country?", 'Iceland' in nordic_countries)