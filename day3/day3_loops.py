## WHILE

# * EXERCISE 1

number = 1

while number <= 100:
    print(number)
    number += 1

# * EXERCISE 2
x = int(input("\nEnter a starting point timer : "))

while x >= 0:
    print(x)
    x -= 1

print("Liftoff!")

# * EXERCISE 3

y = 2

while y <= 50:
    print(y)
    y += 2

# * EXERCISE 4
z = int(input("\nEnter a number : "))
v = 1

while v <= 10:
    print(z, "x", v, "=", z * v)
    v += 1

# * EXERCISE 5
password = ""


while password != "123":
    password = input("Enter your password : ")

print("Login succesfull!")



## FOR

# * EXERCISE 1

for i in range(101):
    print(i)
    