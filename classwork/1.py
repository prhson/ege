from itertools import permutations

graph ='АБ АВ БВ БГ ГД ГЕ ЕЗ ЗД ДВ'.split()
matrix = '67 567 456 35 234 123 12'.split()

print(*range(1,10))
for line in permutations('АБВГДЗЕ'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i,j in graph):
        print (*line)

