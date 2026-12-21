## FOR

# * EXERCISE 1

for i in range(101):
    print(i)

# * EXERCISE 2

x = int(input("\nEnter a number : "))

for i in range(11):
    print(x, "x", i, "=", x * i)

# * EXERCISE 3

for i in range(0, 101, 2):
    print(i)

# * EXERCISE 4

y = int(input("\nEnter a number : "))

for i in range(y):
    y += i

print(y)

# * EXERCISE 5

word = input("\nEnter a word : ")
vowel = 0

for letter in word:
    if letter in "aiuep":
        vowel += 1

print("Vowel in the word : ", vowel)
