# Count vowels in a string
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count

if __name__ == "__main__":
    text = "Python Programming"
    print(f"Vowels in '{text}': {count_vowels(text)}")
