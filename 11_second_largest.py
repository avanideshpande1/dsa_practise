# Find the second largest element in an array
def second_largest(arr):
    if len(arr) < 2:
        return None
    
    first = second = float('-inf')
    for num in arr:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    return second

if __name__ == "__main__":
    numbers = [10, 5, 20, 8, 12]
    print(f"Second largest in {numbers} is {second_largest(numbers)}")
