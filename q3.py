#Question 3
#Write a Python program to: 
#  Create a function that used *args to take monthly salary of any number of months -> calculate_tax(*salaries) 
#  This function calculates tax for each month (10% of salary). Use lambda and map() to calculate the tax and store the taxes into a list 
#  Add all the taxes in the list and return the total tax from the function 
#  Use exception handling while calculating tax to ensure valid numeric salary entries. 
#  Handle TypeError 
#  Handle all other errors 

def calculate_tax(*salaries):
    try:
        for i in salaries:
            if not isinstance(i, (int, float)):
                raise TypeError("Salary must be a numeric value.")

        taxes = list(map(lambda i: i*0.10, salaries))

        return sum(taxes),taxes

    except TypeError as e:
        print("Type Error:", e)

    except Exception as e:
        print("Error:", e)

salarie = [30000, 45000, 50000, 40000]
total_tax,taxes=calculate_tax(salarie)

print(f'Total Tex{total_tax}\nTaxes{taxes}')
