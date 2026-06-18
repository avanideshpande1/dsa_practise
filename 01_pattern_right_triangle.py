# Print a right-angled triangle pattern
def print_right_triangle(n):
    for i in range(1, n + 1):
        print('*' * i)

if __name__ == "__main__":
    print_right_triangle(5)
