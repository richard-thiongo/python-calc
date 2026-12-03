def math():
    result = 2 +3 * 4
    result_2 = (2+2) * 4
    name ="Richard"
    age = 18
    numbers = [1, 2, 3, 4, 5]
    coordinates = (10.0, 20.0)
    person = {"name": "Richard", "age": 18, "city": "Nairobi"}
    set_numbers = {1, 2, 3, 4, 5}
    is_adult = True
    nothing = None

    print(f"The result of (2 + 2) * 4 is: {result_2}")
    print(f"The result of 2 + 3 * 4 is: {result}")
    print(type(name))   
    print(type(age))
    print(type(numbers))
    print(type(coordinates))
    print(type(person))
    print(type(set_numbers))
    print(type(is_adult))
    print(type(nothing))
    return result

     
math()



# Statements

statement_1 = 5 +3-2+4 \
              + 6 -1

statement_2 = (5 + 3 - 2 + 4
               + 6 - 1)


# Multiple statements on a single line using semicolon
statement_3 = 5 + 3; statement_4 = 2 + 4

"""
This is a comment that crosses
more than one line.
"""


# Importing system

import math

# Importing specific functions from a module
from math import sqrt, pi

# Indentation
if True:
    print("This is indentation")


# Input and Output

name = input("Enter your name:")

print("This is an output")

# Arithmetic Operators

"""
Addition: +
Subtraction: -
Multiplication: *
Division: / 
Modulus: %
Exponentiation: **  
Floor Division: //

"""
def arithmetic_operators():
    a = 10
    b = 3

    addition = a + b
    subtraction = a - b
    multiplication = a * b
    division = a / b
    modulus = a % b
    exponentiation = a ** b
    floor_division = a // b

    print(f"Addition: {addition}")
    print(f"Subtraction: {subtraction}")
    print(f"Multiplication: {multiplication}")
    print(f"Division: {division}")
    print(f"Modulus: {modulus}")
    print(f"Exponentiation: {exponentiation}")
    print(f"Floor Division: {floor_division}")

arithmetic_operators()


# Assinging Values to Variables

# Reassigning values to variables
x = 5
x = 10

# Multiple assignment
a, b, c = 1, 2, 3

# Swapping values of variables
age = 18
name = "Richard"
age, name = name, age

# Same value to multiple variables
x = y = z = 0

# Checking the type of a variable
x = 5
print(type(x))  


# Comparison Operators

# Greater than: >
# Less than: <
# Greater than or equal to: >=
# Less than or equal to: <=
# Equal to: ==
# Not equal to: !=  

# Logical Operators

# AND: and
# OR: or
# NOT: not

# Membership Operators

# in
# not in


# Data Types

#  int, float, bool, str, list, tuple, set, dict, NoneType

"""
Set is an unordered collection of unique elements
    They use curly braces {} 
    It is mutable.

List is an ordered collection of elements that can be changed
    They use square brackets []
    It is mutable.

Tuple is an ordered collection of elements that cannot be changed
    They use parentheses ()
    It is immutable.

"""
int_example = 10
float_example = 10.5
bool_example = True
str_example = "Hello, World!"
list_example = [1, 2, 3, 4, 5]
tuple_example = (1, 2, 3, 4, 5)
set_example = {1, 2, 3, 4, 5}
dict_example = {"name": "Richard", "age": 18}
none_example = None     


# Strings

string_example = "Nairobi is a beautiful city."

# Accessing characters in a string
first_character = string_example[0]

# Slicing strings
substring = string_example[0:7]  # "Nairobi"


# String Methods

# concatenation
string1 = "Hello"
string2 = "World"
concatenated_string = string1 + string2

# Length
length = len(string_example)


# Type Conversion

print(float(5))


# If Statements


password = 1234
if password == 1234:
    print("Access granted")


# If-Else Statements

if password == 1234:
    print("Access granted")
else:
    print("Access denied")



# Elif Statements

age = 18
if age < 18:
    print("You are a minor.")
elif age >= 18 and age < 65:
    print("You are an adult.")
else:
    print("You are a senior.")


# For Loops

for i in range(5):
    print(i)


# While Loops

i = 0
while i < 5:
    print(i)
    i += 1
