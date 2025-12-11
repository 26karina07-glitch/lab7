def grade_scores(scores):
    grades = {'A': [], 'B': [], 'C': [], 'D': [], 'F': []}

    for s in scores:
        if 90 <= s <= 100:
            grades['A'].append(s)
        elif 80 <= s <= 89:
            grades['B'].append(s)
        elif 70 <= s <= 79:
            grades['C'].append(s)
        elif 60 <= s <= 69:
            grades['D'].append(s)
        else:
            grades['F'].append(s)

    return grades
scores = list(map(int, input("Введіть бали: ").split()))
result = grade_scores(scores)
print(result)
