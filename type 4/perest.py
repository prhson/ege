from itertools import permutations

ans = 0
for val in set(permutations('ВОРОТА')):
    val = ''.join(val)
    # ЕСЛИ ЕСТЬ ОДИНАКОВЫЕ ТО  SET ОБЯЗАТЕЛЬНО
    for i in 'OA':
       val = val.replace(i, '*')
    if '**' not in val:
           ans += 1
print(ans)