#Question 5

# Write a generator function fibonacci(n) that yields the first n Fibonacci numbers. 
# Use it with a for loop and also demonstrate using next() manually for the first 4 

def fibonacci(n):
    a, b = 0, 1
    for i in range(n):
        yield a
        a, b = b, a + b


print("Using for loop:")
for num in fibonacci(10):
    print(num, end=" ")

print("\n")
print("Using next() manually:")
fib = fibonacci(10)

print(next(fib))
print(next(fib))
print(next(fib))
print(next(fib))
