# * EXERCISE 1

languages = ["Python", "C++"]
new_languages = ["Java", "Go"]

languages.append(new_languages)

print(languages)

languages = ["Python", "C++"]

languages.extend(new_languages)
print(languages)

# * EXERCISE 2

frontend = ["HTML", "CSS"]
backend = ["Python", "PHP"]

fullstack = frontend + backend
print(fullstack)

print(frontend)
print(backend)

# They did not change after fullstack operation

# * EXERCISE 3

languages = []
frameworks = []

for i in range(3):
    lang = input("Enter programming languages : ")
    languages.append(lang)

for i in range(3):
    frame = input("Enter frameworks : ")
    frameworks.append(frame)

languages.extend(frameworks)
print(languages)

# * EXERCISE 4

morning_tasks = ["Study Python", "Read documentation"]
evening_tasks = ["Practice coding", "Review GitHub"]

daily_task = morning_tasks + evening_tasks
daily_task.append("Review notes")
print(daily_task)

print(morning_tasks)
print(evening_tasks)