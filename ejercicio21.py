
def fibonacci_10():
    a, b = 0, 1
    res = []
    for _ in range(10):
        res.append(a)
        a, b = b, a + b
    return res

if __name__ == "__main__":
    print(fibonacci_10())
