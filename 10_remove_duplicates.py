# Remove duplicates from a list
def remove_duplicates(arr):
    unique_list = []
    for item in arr:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list

if __name__ == "__main__":
    numbers = [1, 2, 2, 3, 4, 4, 5]
    print(f"Unique elements: {remove_duplicates(numbers)}")
