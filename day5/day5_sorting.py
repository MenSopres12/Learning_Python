# * EXERCISE 1

numbers = [45, 12, 89, 33, 21, 67, 5]

numbers.sort()
print(numbers)

numbers = [45, 12, 89, 33, 21, 67, 5]
numbers.sort(reverse=True)

# * EXERCISE 2

scores = [75, 90, 60, 85, 70, 95]
scoressorted = sorted(scores)
print(scores)
print(scoressorted)

new_score = sorted(scores, reverse=True)

print(new_score)

# * EXERCISE 3

languages = ["Python", "Java", "C++", "Go", "Rust", "JavaScript"]

languages.sort()
print(languages)

lang2 = sorted(languages, reverse=True)
print(lang2)

# * EXERCISE 4

scores3 = [78, 90, 65, 88, 95, 72, 85, 60, 92, 80]

highest = sorted(scores3, reverse=True)
print(highest[0])

lowest = sorted(scores3)
print(lowest[0])

sorted_last = sorted(scores3)
print(sorted_last)
print(sorted)

