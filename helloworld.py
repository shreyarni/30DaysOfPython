#  Day 1 - 30DaysOfPython Challenge
#  EXERCISE 1

print(3 + 4)             # addition(+)
print(3 - 4)             # subtraction(-)
print(3 * 4)             # multiplication(*)
print(3 / 4)             # division(/)
print(3 ** 4)            # exponential(**)
print(3 % 4)             # modulus(%)
print(3 // 4)            # Floor division operator(//)

# Checking data types
print(type(10))          
print(type(9.8))
print(type(3.14))
print(type(4 - 4j))
print(type(['Asabeneh', 'Python', 'Finland']))  
print(type("Shreya"))
print(type("Rani"))
print(type("India"))
print(type(True))

# EXERCISE 3
person= {
'first_name':'Asabeneh',
'last_name':'Yetayeh',
'country':'Finland',
'age':250,
'is_married':True,
'skills':['JS', 'React', 'Node', 'Python']
}
print(person['first_name'])

x1, y1 = map(float, input("Enter two points: ").split())
x2, y2 = map(float, input("Enter second points: ").split())

dist = ((x2-x1)**2 + (y2-y1)**2)**0.5
print("The distance between the two points is: ", round(dist,2))2 3 