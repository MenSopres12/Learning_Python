numbers = [10, 20, 30, 40, 50, 60, 70]
languages = ["Python", "C++", "Java", "Go", "Rust", "C#"]

# * EXERCISE 1
print("3 elements : ", numbers[:3:1])

print("3 last elements : ", numbers[-3::1])

print("1=5 elements : ", numbers[2:6:1])

print("5 elements : ", numbers[:5:1])

print("3 elements : ", numbers[2::1])

# * EXERCISE 2

print("Every 2nd elements : ", numbers[::2])

print("Every 3rd elements : ", numbers[::3])

print("1-6 skip 1 elements : ", numbers[1:-1:2])

print("0-5 skip 1 elements : ", numbers[0:6:2])

# *  EXERCISE 3

print("Reverse all elements : ", numbers[::-1])

print("Reverse 3 last elements : ", numbers[:3:-1])

print("Reverse 5-1 elements : ", numbers[6:1:-1])

print("Reverse every 2 elements : ", numbers[::-2])

# * EXERCISE 4

print("First 2 languages : ", languages[:2:1])

print("Last 2 languages : ", languages[-2::1])

print("1-4 languages : ", languages[1:5:1])

print("Reverse languages : ", languages[::-1])

print("Every 2nd languages : ", languages[::2])


# * EXERCISE 5

lang = []

for i in range(5):
    lang1 = input("Enter your programming languages : ")
    lang.append(lang1)

print("First 3 languages : ", lang[0:3:1])
print("Last 2 languages : ", lang[-2::1])
print("Reverse languages : ", lang[::-1])


# * EXERCISE 6

scores = [75, 80, 90, 65, 85, 95, 70, 88, 92, 78]

print("First 5 scores : ", scores[:5:1])
print("Last 5 scores : ", scores[-5::1])
print("Even scores : ", scores[::2])
print("Reverse : ", scores[::-1])

scoresnew = scores[2:8:1]
print("New scores : ", scoresnew)


# * EXERCISE 7

random = [1, 2, 3, 4 ,5 ,6, 7, 8, 9, 10]

print("First 4 elements : ", random[:4:1])
print("Middle element : ", random[4:6:1])
print("Last 4 element : ", random[6::1])
print("Reversed elements : ", random[::-1])
print("Every 3rd elements : ", random[::3])

