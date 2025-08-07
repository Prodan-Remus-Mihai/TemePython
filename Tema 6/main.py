####################################
############## Task 1 ##############
####################################
def calculate(*args, operation='+'):
    if not args:
        return 0

    try:
        result = args[0]
        for num in args[1:]:
            if operation == '+':
                result += num
            elif operation == '-':
                result -= num
            elif operation == '*':
                result *= num
            elif operation == '/':
                if num == 0:
                    raise ZeroDivisionError("Cannot divide by zero.")
                result /= num
            else:
                raise ValueError("Unsupported operation.")
        return result
    except ZeroDivisionError as zde:
        return f"Error: {zde}"
    except Exception as e:
        return f"Error: {e}"

print(calculate(2, 3, 4, operation='*'))
print(calculate(10, 0, operation='/'))
print(calculate(operation='-'))
print(calculate(5, 1, 1, operation='-'))

####################################
############## Task 2 ##############
####################################

names = ["Lucas", "Nataly", "Megi", "Maria", "Steven"]
scores = [85, 92, 78, 81, 67]
listOfPairs = [(name,score) for name,score in zip(names,scores)]
sorted_students = sorted(listOfPairs, key=lambda x: x[1], reverse=True)
sorted_promoted = [pair for pair in sorted_students if pair[1] >= 80]
print(listOfPairs)
print(sorted_students)
print(sorted_promoted)

####################################
############## Task 3 ##############
####################################

def check_age(age):
    try:

        age = int(age)
        if age < 0 or age > 120:
            raise ValueError("You can't be that age")
        if age == "":
            raise ValueError("You must enter your age")
        print("Validation complete")
    except ValueError as ve:
        print(f"ValueError: {ve}")


age = input("Enter your age: ")
check_age(age)