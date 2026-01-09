x = int(input("Enter a number: "))

a, b = 0, 1
print("Fibonacci series:")

for i in range(x):
    print(a, end=" ")
    a, b = b, a + b
