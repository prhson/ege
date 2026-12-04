# формирует все возможные перестановки
from itertools import permutations

for val in set(permutations('123')):
    val = ''.join(val)