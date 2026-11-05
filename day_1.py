#first starting from input and Concatenation example

# x=12
# print(x)

# result = 12


# name="John"
# print(type(name))


# name = input("What is your name? ")
# print(type("Hello " + name))


#concatenation example


# first_name="gaurav"
# last_name="kumar"

# print("hello" + " " + first_name + " " + last_name)

# first_name = input("What is your first name? ")
# last_name = input("What is your last name? ")
# print("Hello" + " " + first_name + " " + last_name)

# above example is for concatenation and input function in python. It takes input from user and then concatenate it with other string to print the final output.
#  The Trap: You can only concatenate strings with strings. If you try to do "Age: " + 25, Python will crash with a TypeError. You have to convert the number first: "Age: " + str(25).



# The F-String (The DSA Champ )
# Introduced in Python 3.6, f-strings (formatted string literals) are the cleanest, fastest, and most preferred way to handle concatenation and variable formatting in Python.

# You just put an f right before your quotation marks, and you can inject any variable directly inside curly braces {}. Python automatically handles the string conversion for you!


# first_name = input("What is your first name? ")
# age = int(input("What is your age? "))

# print(f"Hello {first_name}, you are {age} years old.")


# The .join() Method (The Multi-Tool)
# If you have a massive List of strings and you want to glue them all together with something between them (like spaces or commas), do not use a loop with +. It slows your code down. Use .join() instead.


# words = ["Python", "is", "awesome!"]
# sentence = " ".join(words)
# print(sentence)  # Output: Python is awesome!




# and apart from this we also have sys.stdin.readline() which is a faster way to read input in competitive programming. It reads a line from standard input and returns it as a string, including the newline character at the end. You can use it like this:
# import sys

# # Sample input:
# # 10
# # 20
# a = int(sys.stdin.readline())
# b = int(sys.stdin.readline())
# print(f"Sum: {a + b}")
# Why sys.stdin.readline() is faster than input()

# In Python:

# input() is convenience-focused
# sys.stdin.readline() is speed-focused



# num = int(input("Enter a number: "))
# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# else:    print("Zero")


# basic to check vowels and consonants
# import sys
# ch=str(sys.stdin.readline().strip())
# if ch in 'aeiouAEIOU':  #use in to check if the character is in the string of vowels
#     print("Vowel")
# else:    print("Consonant")

#   first problem 
# *
# * *
# * * *
# * * * *
# * * * * *

import sys
n = int(sys.stdin.readline())

for i in range(1, n + 1):
    print("* " * i)  # print the star pattern with a space after each star