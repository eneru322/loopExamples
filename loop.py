# ============================================================
# PYTHON STUDY FILE
# BASIC LOOPS, NESTED LOOPS AND LOOPING THROUGH OBJECTS IN LISTS
# ============================================================


# ============================================================
# 1. FOR LOOP: REPEAT CODE A SET NUMBER OF TIMES
# ============================================================

for number in range(5):                         # Repeats the loop for numbers 0 to 4.
    print(number)                               # Prints the current number.


# ============================================================
# 2. RANGE(): START, STOP AND STEP
# ============================================================

for number in range(1, 6):                      # Starts at 1 and stops before 6.
    print(number)                               # Prints 1, 2, 3, 4 and 5.

for number in range(0, 10, 2):                  # Starts at 0 and increases by 2.
    print(number)                               # Prints 0, 2, 4, 6 and 8.

for number in range(5, 0, -1):                  # Counts backwards from 5 to 1.
    print(number)                               # Prints the current countdown number.


# ============================================================
# 3. WHILE LOOP: REPEAT WHILE A CONDITION IS TRUE
# ============================================================

counter = 0                                     # Creates a counter starting at zero.

while counter < 5:                              # Repeats while counter is less than 5.
    print(counter)                              # Prints the current counter value.
    counter += 1                                # Adds 1 to counter to avoid an infinite loop.


# ============================================================
# 4. LOOP THROUGH A STRING
# ============================================================

name = "Nazar"                                  # Stores a string in a variable.

for letter in name:                             # Loops through every character in the string.
    print(letter)                               # Prints the current character.


# ============================================================
# 5. LOOP THROUGH A LIST
# ============================================================

names = ["Alex", "Maria", "John"]               # Creates a list containing three names.

for name in names:                              # Loops through every item in the list.
    print(name)                                 # Prints the current name.


# ============================================================
# 6. ACCESS ITEMS USING THEIR INDEX
# ============================================================

for index in range(len(names)):                # Loops through valid list index numbers.
    print(names[index])                         # Gets and prints the item at the current index.


# ============================================================
# 7. ENUMERATE(): GET INDEX AND VALUE TOGETHER
# ============================================================

for index, name in enumerate(names):            # Gets each item's index and value together.
    print(index, name)                          # Prints the index and the name.


# ============================================================
# 8. IF INSIDE A LOOP: CHECK EACH ITEM
# ============================================================

marks = [45, 78, 90, 32, 66]                    # Creates a list of student marks.

for mark in marks:                              # Checks every mark in the list.
    if mark >= 40:                              # Checks whether the current mark is a pass.
        print("Pass")                           # Prints Pass when the condition is true.
    else:                                       # Runs when the mark is below 40.
        print("Fail")                           # Prints Fail when the condition is false.


# ============================================================
# 9. CHECK OBJECTS INSIDE A LIST OF DICTIONARIES
# ============================================================

students = [                                    # Creates a list containing student objects.
    {"ID": "001", "name": "Alex", "age": 21},   # First student dictionary object.
    {"ID": "002", "name": "Maria", "age": 24},  # Second student dictionary object.
    {"ID": "003", "name": "John", "age": 19}    # Third student dictionary object.