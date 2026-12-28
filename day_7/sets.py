# Initial data
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

# ==========================================
# Exercises: Level 1
# ==========================================

# 1. Find the length of the set it_companies
print("Length of it_companies:", len(it_companies))

# 2. Add 'Twitter' to it_companies
it_companies.add('Twitter')
print("After adding Twitter:", it_companies)

# 3. Insert multiple IT companies at once to the set it_companies
it_companies.update(['Nvidia', 'Intel', 'Adobe'])
print("After adding multiple companies:", it_companies)

# 4. Remove one of the companies from the set it_companies
it_companies.remove('Oracle')
print("After removing Oracle:", it_companies)

# 5. Difference between remove and discard
# - remove(): Raises a KeyError if the specified item does not exist in the set.
# - discard(): Does NOT raise an error if the specified item is not found.
it_companies.discard('NonExistentCompany')  # Safe, no error


# ==========================================
# Exercises: Level 2
# ==========================================

# 1. Join A and B
print("A union B:", A.union(B))

# 2. Find A intersection B
print("A intersection B:", A.intersection(B))

# 3. Is A subset of B
print("Is A a subset of B?:", A.issubset(B))

# 4. Are A and B disjoint sets
print("Are A and B disjoint?:", A.isdisjoint(B))

# 5. Join A with B and B with A
print("Join A with B:", A | B)
print("Join B with A:", B | A)

# 6. What is the symmetric difference between A and B
print("Symmetric difference between A and B:", A.symmetric_difference(B))

# 7. Delete the sets completely
del A
del B


# ==========================================
# Exercises: Level 3
# ==========================================

# 1. Convert the ages to a set and compare the length of the list and the set
age_set = set(age)
print("Length of age list:", len(age))
print("Length of age set:", len(age_set))
print("Is the list bigger than the set?:", len(age) > len(age_set))

# 2. Explain the difference between string, list, tuple, and set
# - String: Immutable, ordered sequence of characters (e.g., "hello").
# - List:   Mutable, ordered collection that allows duplicate items (e.g., [1, 2, 2]).
# - Tuple:  Immutable, ordered collection that allows duplicate items (e.g., (1, 2, 2)).
# - Set:    Mutable, unordered, un-indexed collection of unique items (e.g., {1, 2, 3}).

# 3. Count unique words in the sentence using split() and set()
sentence = "I am a teacher and I love to inspire and teach people."
words = sentence.split()
unique_words = set(words)
print("Unique words:", unique_words)
print("Number of unique words:", len(unique_words))