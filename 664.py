def sort_string(s):
    return ''.join(sorted(s, key=str.lower))
s1 = input("Введіть перший рядок: ")

print(sort_string(s1))

