# Exercise 3
# Write a program that takes a list of numbers (for example, a = [5, 10, 15, 20, 25]) 
# and makes a new list of only the first and last elements of the given list. 
# For practice, write this code inside a function.

#-------------------------------------------------------------------

my_list=(input("please, enter 6 numbers ")).split()
my_list= [int(x) for x in my_list]


def my_fun(my_list1):
  return [my_list1[0],my_list1[-1]]


my_fun(my_list)
print(my_fun(my_list))