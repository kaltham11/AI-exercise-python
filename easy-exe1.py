# Exercise 1
# Write a python program that:

# Asks the user about their name
# Save it in a variable called "name"
# Asks the user about their age
# Save it in a variable called "age"
# Print a string stating "The user -name- is -age- years old"
#-------------------------------------------------------------------

name=input("Please, enter your name ").strip().capitalize()
age=input("Please enter your age ")
print(f"The user is {name} and age is {age} yeasr old")