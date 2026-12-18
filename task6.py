calls = 0
def hanoi(n, source, auxiliary, target):
    global calls
    calls += 1
    if n == 0:
        return
    hanoi(n - 1, source, target, auxiliary)
    print("disk", n, ":", source, "->", target)
    hanoi(n - 1, auxiliary, source, target)
n = int(input("Enter number of disks: "))
hanoi(n, "A", "B", "C")
print("Total moves:", 2 ** n - 1)
print("Function calls:", calls)