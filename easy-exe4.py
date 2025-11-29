# Exercise 4
# Write a function that takes an ordered list of numbers (a list where the elements are 
# in order from smallest to largest) and another number. 
# The function decides whether or not the given number is inside the list 
# and returns (then prints) an appropriate boolean.

# -> Solution: https://www.practicepython.org/exercise/2014/11/11/20-element-search.html
# -------------------------------------------------------------------------

my_list=(input("please, enter 6 numbers ")).split()
my_list= [int(x) for x in my_list]
my_list.sort()
num=int(input("Please, enter a number "))

def my_fun(list1,number):
    if number in list1:
        return print(f"{True} the number in the list")
    else:
        return print(f"{False} the number not in the list")


print(my_fun(my_list,num))
