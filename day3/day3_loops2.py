## FOR

# * EXERCISE 1

for i in range(1, 101):
    print(i)

# * EXERCISE 2

x = int(input("\nEnter a number : "))

for i in range(1, 11):
    print(x, "x", i, "=", x * i)

# * EXERCISE 3

for i in range(2, 101, 2):
    print(i)

# * EXERCISE 4

y = int(input("\nEnter a number : "))
b = 0

for i in range(1, y+1):
    b += i

print(b)

# * EXERCISE 5

word = input("\nEnter a word : ")
word = word.lower()
vowel = 0

for letter in word:
    if letter in "aiueo":
        vowel += 1

print("Vowel in the word : ", vowel)
