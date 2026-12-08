from string import printable as alph

for x in alph [:35]:
    num_1 = int(f'6{x}QR{x}',35)
    num_2 = int(f'{x}59SH',35)
    num_3 = int(f'PH{x}69YW',35)

    num = num_1+num_2+num_3
    if num %15==0:
        print(num // 15)