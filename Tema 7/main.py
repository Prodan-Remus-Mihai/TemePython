####################################
############## Task 1 ##############
####################################

file_name = "students.txt"
with open(file_name,'r') as f:
    with open('filtered.txt', 'w') as f1:
        for line in f:
            if line[0].upper() in ['A','E','I','O','U']:
                    f1.write(line)

####################################
############## Task 2 ##############
####################################

with open('log.txt','r') as inf, open('reversed_log.txt','w') as outf:
    lines = inf.readlines()
    print(lines)
    for line in lines[::-1]:
        outf.write(line)

####################################
############## Task 3 ##############
####################################

from report import generate_report
ex = {'Lisa':85, 'Bart': 72, 'Homer': 91, 'Andrei': 82}
print(generate_report(ex))