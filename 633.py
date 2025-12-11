def make_tuple(n):
    t = tuple(i*i for i in range(1, n+1))
    return t

n = int(input("Введіть число: "))
result = make_tuple(n)
print(result)
