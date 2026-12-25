# 1. Concatenate 'Thirty', 'Days', 'Of', 'Python'
thirty_days = 'Thirty' + ' ' + 'Days' + ' ' + 'Of' + ' ' + 'Python'
print(thirty_days)  # Thirty Days Of Python

# 2. Concatenate 'Coding', 'For', 'All'
coding_for_all = 'Coding' + ' ' + 'For' + ' ' + 'All'
print(coding_for_all)  # Coding For All

# 3. Declare variable company
company = 'Coding For All'

# 4. Print company
print(company)

# 5. Print length of company
print(len(company))  # 14

# 6. Uppercase
print(company.upper())  # CODING FOR ALL

# 7. Lowercase
print(company.lower())  # coding for all

# 8. capitalize(), title(), swapcase()
print(company.capitalize())  # Coding for all
print(company.title())       # Coding For All
print(company.swapcase())    # cODING fOR aLL

# 9. Cut (slice) out the first word
first_word = company[6:]  # ' For All' (or company.split(' ', 1)[1] for 'For All')
print(first_word)

# 10. Check if company contains 'Coding'
print(company.index('Coding'))  # 0
print(company.find('Coding'))   # 0
print('Coding' in company)      # True

# 11. Replace 'Coding' with 'Python' (note: case-sensitive in Python)
print(company.replace('Coding', 'Python'))  # Python For All

# 12. Change "Python for Everyone" to "Python for All"
phrase = 'Python for Everyone'
print(phrase.replace('Everyone', 'All'))  # Python for All

# 13. Split 'Coding For All' using space
print(company.split())  # ['Coding', 'For', 'All']

# 14. Split at comma
companies = 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
print(companies.split(', '))  # ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

# 15. Character at index 0
print(company[0])  # C

# 16. Last index of 'Coding For All'
print(len(company) - 1)  # 13

# 17. Character at index 10
print(company[10])  # ' '

# 18. Acronym for 'Python For Everyone'
p_for_e = 'Python For Everyone'
acronym_1 = ''.join(word[0] for word in p_for_e.split())
print(acronym_1)  # PFE

# 19. Acronym for 'Coding For All'
acronym_2 = ''.join(word[0] for word in company.split())
print(acronym_2)  # CFA

# 20. Index of first 'C'
print(company.index('C'))  # 0

# 21. Index of first 'F'
print(company.index('F'))  # 7

# 22. rfind of last 'l' in 'Coding For All People'
people_str = 'Coding For All People'
print(people_str.rfind('l'))  # 19

# 23. index or find of first 'because'
sentence = 'You cannot end a sentence with because because because is a conjunction'
print(sentence.index('because'))  # 31
print(sentence.find('because'))   # 31

# 24. rindex of last 'because'
print(sentence.rindex('because'))  # 47

# 25. Slice out 'because because because'
start = sentence.index('because')
end = sentence.rindex('because') + len('because')
sliced_out = sentence[:start] + sentence[end:]
print(sliced_out)  # You cannot end a sentence with  is a conjunction

# 26. Position of first 'because'
print(sentence.find('because'))  # 31

# 27. Same slice as #25
print(sentence.replace('because because because ', ''))  # You cannot end a sentence with is a conjunction

# 28. Starts with 'Coding'?
print(company.startswith('Coding'))  # True

# 29. Ends with 'coding'?
print(company.endswith('coding'))  # False (case-sensitive)

# 30. Strip leading/trailing whitespace
padded = '   Coding For All      '
print(padded.strip())  # 'Coding For All'

# 31. isidentifier() check
print('30DaysOfPython'.isidentifier())      # False
print('thirty_days_of_python'.isidentifier()) # True

# 32. Join libraries with '# '
libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print('# '.join(libraries))  # Django# Flask# Bottle# Pyramid# Falcon

# 33. New line escape sequence
print('I am enjoying this challenge.\nI just wonder what is next.')

# 34. Tab escape sequence table
print('Name\tAge\tCountry\tCity')
print('Asabeneh\t250\tFinland\tHelsinki')

# 35. String formatting for circle area
radius = 10
area = 3.14 * radius ** 2
print(f'The area of a circle with radius {radius} is {int(area)} meters square.')

# 36. Arithmetic formatted with f-strings
a, b = 8, 6
print(f'{a} + {b} = {a + b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')