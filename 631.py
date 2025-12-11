def make_dict(n):
    d = {}
    for i in range(1, n+1):
        d[i] = i * i
    return d 
n = int(input("Введіть число: "))
result = make_dict(n)
print(result)
