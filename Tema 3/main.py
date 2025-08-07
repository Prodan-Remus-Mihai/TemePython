
####################################
############## Task 1 ##############
####################################

numbers = [10, 20, 30, 40, 50]
print("First elem:", numbers[0])
print("Last elem:", numbers[len(numbers)-1])
print("Middle element: ", numbers[len(numbers)//2])
numbers.append(60)
numbers.insert(1,15)
numbers.pop()
print(len(numbers))
numbers.sort()
print(numbers)

####################################
############## Task 2 ##############
####################################

sentence = "Python is fun because Python is powerful"
target_word = "Python"
new_word = "Programming"
words = sentence.split()
updated_words = words
updated_words = [new_word if word == target_word else word for word in words]
new_sentence = " ".join(updated_words)

print(updated_words)

####################################
############## Task 3 ##############
####################################

word = input("Enter a word: ").strip().lower()

if word == word[::-1]:
    print(f"'{word}' is a palindrome.")
else:
    print(f"'{word}' is not a palindrome.")


####################################
############## Task 4 ##############
####################################

name = "Alice"
age = 30
balance = 1234.56789
membership_date = "2023-08-12"
status = True

print(f"My name is {name} and I am {age} years old.")
print(f"Account Balance: ${balance:>10.2f}")
print(f"Member since: {membership_date}")
print(f"Active member: {'Yes' if status else 'No'}")
