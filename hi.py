def k(n):
    if n <= 1:
        return n
    print(n)
    return k(n - 1)
k(5)