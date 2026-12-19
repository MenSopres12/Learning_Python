# * EXERCISE 1
print('====== ARITHMETIC ======')
a = 25
b = 4

print('\n', a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a**b)
print(a//b)

# * EXERCISE 2
print('\n===== SAVING CALCULATOR ======')
balance = 500000

print('Your balance : ', balance)

print(' - Add 150.000')
balance += 150000

print(' - Spend 75.000')
balance -= 75000

print(' - Double remaining balance')
balance *= 2

print('Final Balance : ', balance)

# * Exercise 3
print('\n====== Student Eligibility ======')
age = 20
gpa = 3.5

print('Is atleast 18 years old? ', age >= 18)
print('Is younger than 18?', age < 18)
print('Has GPA of atleast 3.0?', gpa >= 3.0)
print('Satisfied both requirement?', gpa >= 3.0 and age >= 18)

# * Exercise 4
print('\n====== Login System ======')
username = 'albert'
password = 'py123'

user = input("Username : ")
pass1 = input("Password : ")

success = user == username and pass1 == password
print('Login successful?', success)

# * Exercise 5 (Final)
print('\n====== String Detective ======')
programming_language = "Python"

print('Py' in programming_language)
print('Java' in programming_language)
print('python' in programming_language)
print('Java' not in programming_language)
print('python' == programming_language)