from itertools import permutations

ans = 0
cons = 'ПРБНК'
for val in permutations('ПРОБНИК'):
    val = ''.join(p)
    q += val[0] in cons and val[-1] in cons and not ('ОИ' in val or 'ИО' in val)
print(q)