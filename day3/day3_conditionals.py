# * EXERCISE 1
print("===== EVEN or ODD DETECTOR =====")
x = int(input("Enter a number : "))

if (x % 2 == 0):
    print(x, "is an odd number.")
else :
    print(x, "is an even number.")


# * EXERCISE 2
print('\n===== AGE CLASSIFIER =====')
y = int(input("Enter your age : "))

if (0 < y <= 12):
    print("Child.")
elif (12 < y <= 17):
    print("Teenager.")
elif (17 < y <= 59):
    print("Adult.")
elif (y < 0):
    print("Invalid.")
else:
    print("Senior.")

# * EXERCISE 3
print('\n====== GRADING SYSTEM =====')
z = int(input("Enter your score : "))

if (89 < z <= 100):
    print("A")
elif (79 < z <= 89):
    print("B")
elif(69 < z <= 79):
    print("C")
elif(59 < z <= 69):
    print("D")
elif(z > 100):
    print("Invalid, no more than 100")
elif (z < 0):
    print("Invalid, no less than 0")
else: 
    print("E")

# * EXERCISE 4
print("\n===== LOGIN AUTH =====")
v = input("Enter username : ")
b = input("Enter password : ")

username = "123"
password = "234"

if (v == username and b == password):
    print("Login succesful!")
else:
    print("Login failed!")

# * EXERCISE 5 (Final)
one = int(input("Enter 1st number : "))
two = int(input("Enter 2nd number : "))
three = int(input("Enter 3rd number : "))

if one > two and one > three:
    print("Largest : ", one)
elif two > one and two > three:
    print("Largest : ", two)
else:
    print("Largest : ", three)

if one < two and one < three:
    print("Smallest : ", one)
elif two < one and two < three:
    print("Smallest : ", two)
else:
    print("Smallest : ", three)


if one == two == three:
    equal = True;
else:
    equal = False


print("All numbers are equal :", equal)