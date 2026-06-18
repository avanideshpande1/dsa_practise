# Calculate the sum of all elements in an array
def array_sum(arr):
    total = 0
    for num in arr:
        total += num
    return total

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    print(f"Sum of {numbers} is {array_sum(numbers)}")
