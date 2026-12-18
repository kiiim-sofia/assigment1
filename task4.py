calls = 0
def G(n, p, q):
    global calls
    calls = calls + 1
    if n == 0:
        return p
    if n == 1:
        return q
    return G(n - 1, p, q) + G(n - 2, p, q)
try:
    p, q, n = map(int, input("Enter p q n: ").split())
    if n < 0:
        print("Error: n must be 0 or more")
    elif n > 35:
        print("Error: n is too big, it will take too long")
    else:
        print("G(n) =", G(n, p, q))
        print("Calls:", calls)
except ValueError:
    print("Error: please enter three integers")