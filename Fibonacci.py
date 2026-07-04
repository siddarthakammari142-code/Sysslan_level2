n = int(input("Enter number of terms: "))

a = 0
b = 1

print("Fibonacci Sequence:")

for i in range(n):
    print(a, end=" ")
    
    # Update values
    temp = a + b
    a = b
    b = temp