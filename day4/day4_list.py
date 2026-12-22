# * EXERCISE 1
fruits = ['durian', 'apple', 'mango', 'grape', 'jackfruit']

print('Fruit list : ', fruits)
print('1st fruit : ', fruits[0])
print('3rd fruit : ', fruits[2])
print('Last fruit : ', fruits[-1])

# * EXERCISE 2

info = ['albert', 20, 'UPN', 'Informatics']

for i in info:
    print(i)

print(info[0])
print(info[1])
print(info[2])
print(info[3])

# * EXERCISE 3

numbers = [10, 20, 30, 40, 50, 60, 70]

print('First number : ', numbers[0])
print('Fourth number : ', numbers[3])
print('Last number : ', numbers[-1])
print('2nd to last number : ', numbers[-2])

# * EXERCISE 4

shopping_list = ["Rice", "Eggs", "Milk", "Bread"]

shopping_list[2] = "Coffee"
print(shopping_list)
shopping_list.append("Sugar")
shopping_list.insert(1, "Butter")
print(shopping_list)

# * EXERCISE 5

games = ["Minecraft", "Valorant", "GTA V", "Dota 2", "Roblox"]

games.remove("Roblox")
deleted_games = games.pop(1)
print(deleted_games)
del games[0]
print(games)

# * EXERCISE 6

task = []

task.append('Check')
task.append('Beebop')
task.append('Melor')
task.insert(0, 'Urgent task')
task.remove('Beebop')

removedtask = task.pop(2)
print(task)
print(removedtask)