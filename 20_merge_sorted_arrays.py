# Merge two sorted arrays into one sorted array
def merge_arrays(arr1, arr2):
    merged = []
    i, j = 0, 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            merged.append(arr1[i])
            i += 1
        else:
            merged.append(arr2[j])
            j += 1
            
    # Add remaining elements
    merged.extend(arr1[i:])
    merged.extend(arr2[j:])
    return merged

if __name__ == "__main__":
    list1 = [1, 3, 5]
    list2 = [2, 4, 6]
    print(f"Merged array: {merge_arrays(list1, list2)}")
