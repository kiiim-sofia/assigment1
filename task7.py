calls = 0
def count_paths(r, c):
    global calls
    calls += 1
    if r == 1 or c == 1:
        return 1
    return count_paths(r - 1, c) + count_paths(r, c - 1)
r, c = map(int, input().split())
if r < 1 or c < 1:
    print("Invalid grid size")
else:
    result = count_paths(r, c)
    print("Paths:", result)
    print("Calls:", calls)