# Reverse an array in-place
def reverse_array(arr):
    left = 0
    right = len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    print(f"Reversed: {reverse_array(numbers)}")
