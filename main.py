#1 Introduction to Python
print("Hello, Python!")
print("Python is easy to learn.")

#2 Features of Python
x = 10
y = 20
print(x + y)

#3 Indentation in Python
if 10 > 5:
    print("10 is greater than 5")   # Proper indentation


# This will cause error:

# if 10 > 5:
# print("Error")   # IndentationError

#4 Variables and Comments
# This is a comment
name = "Ali"
age = 18
print(name, age)

#5 Type Casting
x = "10"
y = int(x)      # string to int
z = float(y)    # int to float

print(y)
print(z)

#6 Variable Naming Styles
# Camel Case
studentName = "Ahmed"

# Snake Case
student_name = "Ahmed"

# Pascal Case
StudentName = "Ahmed"

#7 Legal and Illegal Variables
# Legal
name = "Ali"
_age = 20
marks1 = 90

# Illegal (DON'T RUN)
# 1name = "Ali"
# my-name = "Ali"
# class = 10

#8 Python Statements
print("Single statement")

x = 10; y = 20; print(x + y)   # Multiple statements

#9 Python Data Types
a = 10          # int
b = 3.5         # float
c = "Python"    # string
d = True        # boolean
e = [1, 2, 3]   # list

print(type(a), type(b), type(c), type(d), type(e))

#10 Global and Local Variables
x = 100   # Global variable

def show():
    x = 50   # Local variable
    print("Inside function:", x)

show()
print("Outside function:", x)

#11 Strings in Python
text = "Python Programming"
print(text)

#12 String Concatenation
first = "Hello"
second = "World"

print(first + " " + second)

#13 Modifying Strings
msg = "python"
print(msg.upper())
print(msg.lower())
print(msg.replace("python", "Java"))

#14 Checking Strings & Methods
text = "Hello Python"

print("Python" in text)
print(text.startswith("Hello"))
print(text.endswith("Python"))
print(len(text))

#15 Operators in Python
a = 10
b = 3

print(a + b)   # Arithmetic
print(a > b)   # Comparison
print(a == b)  # Equality
print(a and b) # Logical

#16 Arrays in Python
from array import array

arr = array('i', [1, 2, 3, 4])
print(arr)

#17 Lists in Python
numbers = [10, 20, 30, 40]
print(numbers)

#18 Properties of Lists
my_list = [1, 2, 3]
my_list[0] = 100     # Mutable
print(my_list)

#19 List Functions
nums = [5, 2, 9, 1]

print(len(nums))
print(max(nums))
print(min(nums))

#20 Types of Lists
mixed = [1, "Python", 3.5, True]
nested = [[1, 2], [3, 4]]

print(mixed)
print(nested)

#21 Remove List Items
items = [10, 20, 30, 40]

items.remove(20)
items.pop()
del items[0]

print(items)

#22 Loops in Lists
nums = [1, 2, 3, 4]

for i in nums:
    print(i)

#23 Loops in Python
# For loop
for i in range(5):
    print(i)

# While loop
x = 0
while x < 3:
    print(x)
    x += 1

#24 Nested For Loop
for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)

#25 Range in Python
for i in range(2, 10, 2):
    print(i)

#26 pass Statement
for i in range(5):
    if i == 3:
        pass   # Placeholder
    print(i)

#27 Program 1 (Using Multiple Concepts)
name = input("Enter name: ")
marks = int(input("Enter marks: "))

if marks >= 50:
    print(name, "Passed")
else:
    print(name, "Failed")

#28 Program 2 (Lists + Loops)
numbers = [10, 20, 30, 40]
total = 0

for num in numbers:
    total += num

print("Sum =", total)