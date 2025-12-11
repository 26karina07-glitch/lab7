def add(a, b):
    if b == 0:
        return a
    elif b > 0:
        return add(a + 1, b - 1)
    else:  # b < 0
        return add(a - 1, b + 1)
a = int(input("Введіть a: "))
b = int(input("Введіть b: "))
result = add(a, b)
print(result)
