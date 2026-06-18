# Generate Fibonacci series up to n terms
def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq

if __name__ == "__main__":
    terms = 7
    print(f"First {terms} Fibonacci numbers: {fibonacci(terms)}")
