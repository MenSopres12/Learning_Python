# * EXERCISE 1
first_name = input("Input first name : ")
last_name = input("Input last name : ")
full_name = first_name + " " + last_name

print('===== NAME INFORMATION =====')
print('Full Name : ',full_name)
print('Uppercase : ', full_name.upper())
print('Lowercase : ', full_name.lower())
print('Title Case : ', full_name.title())
print('Total Character : ', full_name.__len__())

# * EXERCISE 2 
print('\n===== STRING SLICING =====')
word = input("Enter a word : ")

print("First character : ", word[0])
print("Last character : ", word[-1])
print("Reversed :", word[::-1])
print("Length : ", len(word))
