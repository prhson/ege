from itertools import permutations

ans = 0
for val in set(permutations('ВОРОТА')):
    val = ''.join(val)
    # ЕСЛИ ЕСТЬ ОДИНАКОВЫЕ ТО  SET ОБЯЗАТЕЛЬНО
    if 'OA' not in val and 'AO' not in val and '00' not in val:
        ans += 1
