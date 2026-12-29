# 1. Create an empty dictionary called dog
dog = {}

# 2. Add name, color, breed, legs, age to the dog dictionary
dog['name'] = 'Rex'
dog['color'] = 'Golden'
dog['breed'] = 'Labrador'
dog['legs'] = 4
dog['age'] = 3
print("Dog dictionary:", dog)

# 3. Create a student dictionary and add first_name, last_name, gender, age,
#    marital status, skills, country, city and address as keys for the dictionary
student = {
    'first_name': 'Aarav',
    'last_name': 'Sharma',
    'gender': 'Male',
    'age': 21,
    'marital_status': 'Single',
    'skills': ['Python', 'SQL', 'Git'],
    'country': 'India',
    'city': 'Noida',
    'address': {
        'street': 'Sector 62',
        'zipcode': '201309'
    }
}
print("Student dictionary:", student)

# 4. Get the length of the student dictionary
print("Length of student dictionary:", len(student))

# 5. Get the value of skills and check the data type, it should be a list
skills = student['skills']
print("Skills:", skills)
print("Type of skills:", type(skills))

# 6. Modify the skills values by adding one or two skills
student['skills'].extend(['HTML', 'Docker'])
print("Updated skills:", student['skills'])

# 7. Get the dictionary keys as a list
keys = list(student.keys())
print("Keys:", keys)

# 8. Get the dictionary values as a list
values = list(student.values())
print("Values:", values)

# 9. Change the dictionary to a list of tuples using items() method
items_list = list(student.items())
print("Items as list of tuples:", items_list)

# 10. Delete one of the items in the dictionary
student.pop('marital_status')
print("Student after deleting marital_status:", student)

# 11. Delete one of the dictionaries
del dog