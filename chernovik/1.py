print('w x y z')
for w in range(2):
    for x in range(2):
        for y in range(2):
            for z in range(2):
                F = ((x <=(z == w)) or not(y<=w))
                if not F:
                    print(w, x, y, z)



