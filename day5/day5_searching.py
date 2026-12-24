# * EXERCISE 1

fruits = ["Apple", "Banana", "Orange", "Mango", "Grape"]

position_orange = fruits.index("Orange")
position_apple = fruits.index("Apple")

print(position_orange)
print(position_apple)

# * EXERCISE 2

numbers = [10, 20, 10, 30, 10, 40, 20, 50]

count_10 = numbers.count(10)
count_20 = numbers.count(20)
count_30 = numbers.count(30)

print(count_10, count_20, count_30)

# * EXERCISE 3

languages = ["Python", "Java", "Python", "C++", "JavaScript", "Python", "Go"]

position_python = languages.index("Python")
count_python = languages.count("Python")
position_java = languages.index("JavaScript")
count_java = languages.index("JavaScript")

# * EXERCISE 4

programming_languages = []

for i in range(5):
    langg = input("Enter programming languages : ")
    programming_languages.append(langg)

searc = input("Enter a language to search : ")
count_search = programming_languages.count(searc)
print(count_search)
index_search = programming_languages.index(searc)
print(index_search)
