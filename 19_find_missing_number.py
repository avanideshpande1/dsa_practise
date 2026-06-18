# Find the missing number in an array of 1 to N
def find_missing_number(arr, n):
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return expected_sum - actual_sum

if __name__ == "__main__":
    numbers = [1, 2, 4, 5, 6] # 3 is missing, N=6
    print(f"The missing number is: {find_missing_number(numbers, 6)}")
