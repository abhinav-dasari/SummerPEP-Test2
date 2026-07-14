# Using list comprehension, create a list of all numbers from 1 to 50 that are divisible by 3. 
# Print the list and also print its length.
#Qustion 1
divided_by_3=[i for i in range(1,50) if i%3==0]
print(f'{divided_by_3} numbers divided by 3\n{len(divided_by_3)} ')
