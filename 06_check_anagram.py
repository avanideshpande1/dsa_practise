# Check if two strings are anagrams
def are_anagrams(str1, str2):
    # If lengths are different, they can't be anagrams
    if len(str1) != len(str2):
        return False
    return sorted(str1) == sorted(str2)

if __name__ == "__main__":
    s1, s2 = "listen", "silent"
    print(f"Are '{s1}' and '{s2}' anagrams? {are_anagrams(s1, s2)}")
