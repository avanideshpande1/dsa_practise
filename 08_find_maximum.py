# Find the maximum element in an array
def find_max(arr):
    if not arr:
        return None
    max_val = arr[0]
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val

if __name__ == "__main__":
    numbers = [14, 27, 8, 42, 11]
    print(f"Max in {numbers} is {find_max(numbers)}")
