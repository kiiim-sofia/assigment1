calls = 0
def find_max(arr, n):
    global calls
    calls += 1
    if n == 1:
        return arr[0]
    previous = find_max(arr, n - 1)
    if arr[n - 1] > previous:
        return arr[n - 1]
    return previous
n = int(input())
arr = list(map(int, input().split()))
if n > 0:
    print(find_max(arr, n))
    print("Calls:", calls)
else:
    print("Array is empty")