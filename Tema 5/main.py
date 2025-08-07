####################################
############## Task 1 ##############
####################################
word1 = "listen"
word2 = "silent"

dict1 = dict()
dict2 = {}
for char in word1:
    dict1[char] = dict1.get(char,0) + 1
for char in word2:
    dict2[char] = dict2.get(char,0) + 1
print(dict1)
print(dict2)

if dict1 == dict2:
    print("Anagrams")
else:
    print("Not anagrams")

del dict1['s']
print(dict1)
print(dict2)

if dict1 == dict2:
    print("Anagrams")
else:
    print("Not anagrams")

####################################
############## Task 2 ##############
####################################

grades = {"Alice":"A","Bob":"B","Charlie":"A","Diana":"C"}
inverted ={}

for key, value in grades.items():
    if value in inverted.keys():
        inverted[value].append(key)
    else:
        inverted[value] = [key]


print(inverted)

####################################
############## Task 3 ##############
####################################

testing = {"Ana", "Bob", "Charlie", "Diana"}
development = {"Charlie", "Eve", "Frank", "Ana"}
devops = {"George", "Ana", "Bob", "Eve"}

listAllSessions = testing & development & devops
listOnlyOneSession = (testing - development - devops) | (development - testing - devops) | (devops - testing - development)
listAllAttendees = testing | development | devops
listCopy = development.copy()
development.clear()
print(listAllSessions)
print(listOnlyOneSession)
print(testing.issubset(devops))
print(sorted(listAllAttendees))
print(listCopy)

####################################
############## Task 4 ##############
####################################

sq_list = [num ** 2 for num in range(11)]
setDiv  = {num for num in range(1, 51) if num % 7 == 0}
score = {"Alice": 85, "Bob": 59, "Charlie": 92}
dictScore = {key:value for key, value in score.items() if  value >= 60}
students = ["Michael", "David", "Liza"]
weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri"]
dictStudentDays = {student: {day: day in ["Mon","Wed"] for day in weekdays } for student in students }
print(sq_list)
print(setDiv)
print(dictScore)
print(dictStudentDays)
