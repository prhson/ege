from itertools import product

cnt = 0
for tpl in product('01234', repeat=7):
    x = ''.join(tpl)
    if x[0] != '0' and x.count('0') == 1 and x.count('1') <= 2 and x == x[::-1]:
        cnt += 1

print(cnt)