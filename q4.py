#Question 4
# Write a program that: 
# a) Uses the map() function with a lambda to convert a list of temperatures in Celsius to Fahrenheit. 
# Formula: F = (C × 9/5) + 32 
# b) Uses the filter() function with a lambda to keep only temperatures above 100°F from the result 
# c) Prints both results 

def temperatures(celsius):
    Celsius_To_Fahrenheit=list(map(lambda c:(c*9/5)+32,celsius))

    above_100 = list(filter(lambda f: f > 100, Celsius_To_Fahrenheit))

    return Celsius_To_Fahrenheit,above_100

temp=[0,50,84,95,32]

fahrenheit, high_temp = temperatures(temp)

print(f'Celsius To Fahrenheit {fahrenheit}\nTemperature Above 100{high_temp}')
