def greet(name):
    return f"Hello, {name}!"

def fibonacci(n):
    """计算斐波那契数列第 n 项。"""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

print(greet("OpenClaw"))
print(f"fibonacci(10) = {fibonacci(10)}")
