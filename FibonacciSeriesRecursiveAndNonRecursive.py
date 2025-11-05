def fibonacci_iterative(n):
    first, second = 0, 1
    print(f"Fibonacci Series up to {n} terms:")
    for _ in range(n):
        print(first, end=" ")
        next = first + second
        first = second
        second = next

n = int(input("Enter the number of terms: "))
fibonacci_iterative(n)

def fibonacci_recursive(n):
    if n <= 1:
        return n
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

n = int(input("Enter the number of terms: "))
print(f"Fibonacci Series up to {n} terms:")
for i in range(n):
    print(fibonacci_recursive(i), end=" ")
