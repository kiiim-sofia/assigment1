import sys
sys.setrecursionlimit(5000)
calls1 = 0
calls2 = 0
def power1(a, n, m):
    global calls1
    calls1 += 1
    if n == 0:
        return 1 % m
    return (a * power1(a, n - 1, m)) % m


def power2(a, n, m):
    global calls2
    calls2 += 1
    if n == 0:
        return 1 % m
    half = power2(a, n // 2, m)
    result = (half * half) % m

    if n % 2 == 1:
        result = (result * a) % m
    return result
a, n, m = map(int, input().split())
if n < 0 or m <= 0:
    print("Invalid input")
else:
    print("First function:", power1(a, n, m))
    print("First calls:", calls1)

    print("Second function:", power2(a, n, m))
    print("Second calls:", calls2)
    choice = input("Run additional tests? (yes/no): ")
    if choice.lower() == "yes":
        for k in [10, 100, 1000]:
            calls1 = 0
            calls2 = 0
            power1(a, k, m)
            power2(a, k, m)

            print("n =", k)
            print("First calls:", calls1)
            print("Second calls:", calls2)