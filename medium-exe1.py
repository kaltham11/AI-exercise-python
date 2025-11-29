# Exercise 1
# Write a Python program to find three numbers from an array such that the sum of 
# three numbers equal to zero. Input : [-1,0,1,2,-1,-4] Output : [[-1, -1, 2], [-1, 0, 1]] 
# Note : Find the unique triplets in the array.
# ---------------------------------------------------------------------------------------

a1=[-1,0,1,2,-1,-4]
a1.sort()
result=[]

def my_fun(my_array):
   for i in range(len(my_array)):
    if i>0 and my_array[i]==my_array[i-1]:
      continue
    num=my_array[i]
    left=i+1
    right=len(my_array)-1
    while left<right:
       total=num+my_array[left]+my_array[right]
       if(total==0):
        sum=[num, my_array[left],my_array[right] ]
        result.append(sum)
        left+=1
        right-=1
       elif(total>0):
        right-=1
       else:
        left+=1
   return result
   
print(my_fun(a1))


