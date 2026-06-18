# Perform a linear search on an array
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i # Return the index if found
    return -1 # Return -1 if not found

if __name__ == "__main__":
    numbers = [4, 2, 8, 3, 1, 5]
    target = 8
    print(f"Index of {target}: {linear_search(numbers, target)}")
