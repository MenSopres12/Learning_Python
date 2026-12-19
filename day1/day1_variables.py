
# * EXERCISE
name = 'albert'
age = 20
heig = 174.5
student = True
univ = 'UPN Veteran Yogyakarta'
print('===== PERSONAL PROFILE =====')
print('Name :', name) 
print('Age :', age)
print('Height :', heig)
print('Student :', student)
print('University : ', univ)

print('')

print('===== DATA TYPES =====')
print(type(name))
print(type(age))
print(type(heig))
print(type(student))
print(type(univ))

# * EXERCISE 2
print('\n===== SIMPLE CALCULATOR =====')
x = 20
y = 4

print('First Number : ', x)
print('Second Number : ', y, '\n')
print('Addition : ', x + y)
print('Substraction : ', x - y)
print('Multiplication : ', x * y)
print('Division : ', x / y)
print('Modulus : ', x % y)
print('Exponentiation : ', x ** y)
print('Floor Division : ', x // y)

# * EXERCISE 3
print('\n===== TEMPERATURE CONVERTER =====')
celc = 30.0

print('Celcius : ', celc)
print('Fahrenheit : ', (celc * 9/5) + 32)
print('Kelvin : ', celc + 273.15)

# * EXERCISE 4
print('\n ===== SHOP RECEIPT ======')
prod = 'Keyboard'
price = 150000
quant = 2
disc = '10%'
disccalc = 10/100
subtotal = price * quant
discamnt = subtotal * disccalc
finalpr = subtotal - discamnt

print('Product : ', prod)
print('Price : ', price)
print('Quantity : ', quant)
print('Subtotal : ', subtotal)
print('Discount :', disc)
print('Discount Amount : ', discamnt)
print('Final Price : ', finalpr)

# * EXERCISE 5 (FINAL)
print('\n ====== STUDENT REGISTRATION ======')
name1 = input('Enter your name : ')
age1 = int(input('Enter your age : '))
univ1 = str(input('Enter your university name : '))
gpa = float(input('Enter your GPA : '))
active = bool(input('Are you an active student? ').lower() == 'true')

print('===== REGISTRATION COMPLETE =====')
print('Name : ', name1)
print('Age : ', age1)
print('University : ', univ1)
print('GPA : ', gpa)
print('Active Student : ', active)