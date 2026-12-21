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

user = "123"
pass = "234"

if (v == user):
    if (b == pass):
        print("Login succesfull!")
    else: 
        print("Password is wrong")
