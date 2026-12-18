calls = 0
def digit_sum(n, b):
    global calls
    calls += 1
    if n < 0:                      
        return digit_sum(-n, b)
    if n < b:                      
        return n
    return n % b + digit_sum(n // b, b)
try:
    n, b = map(int, input("Enter n and base b: ").split())
    if b < 2:
        print("Error: base must be at least 2")
    else:
        print("Sum of digits:", digit_sum(n, b))
        print("Calls:", calls)
except ValueError:
    print("Error: enter two integers")
except RecursionError:
    print("Error: the number is too long")