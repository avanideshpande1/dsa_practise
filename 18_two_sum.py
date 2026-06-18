# Find two numbers in an array that add up to a target (Brute Force)
def two_sum(arr, target):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                return [i, j]
    return []

if __name__ == "__main__":
    numbers = [2, 7, 11, 15]
    target = 9
    print(f"Indices of numbers adding to {target}: {two_sum(numbers, target)}")
