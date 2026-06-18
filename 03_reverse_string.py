# Reverse a string using slicing
def reverse_string(s):
    return s[::-1]

if __name__ == "__main__":
    text = "hello world"
    print(f"Original: {text}\nReversed: {reverse_string(text)}")
