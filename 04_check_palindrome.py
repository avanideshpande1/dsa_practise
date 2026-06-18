# Check if a string is a palindrome
def is_palindrome(s):
    s = s.lower().replace(" ", "") # handle spaces and cases
    return s == s[::-1]

if __name__ == "__main__":
    word = "Racecar"
    print(f"Is '{word}' a palindrome? {is_palindrome(word)}")
