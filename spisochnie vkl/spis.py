n = []
for i in range(0,10):
    n.append(i)
print([i for i in range(0,10)])


# заполнить список четными цифрами до 9

print([i for i in range(0,10,2)])

#АЙ ДЕЛЕМ НА ДВА ЭТО СКИДКА ПОТОМ ПЕРЕБИРАЕМ ЧЕРЕЗ ДАТУ

data = [100,50,250,500,30,70]

print([i/ 2 for i in data if i>100])
#нижний и верх регистор
user_data = ['иВаНоВ','ИваН',"ИВаНоВИч"]
print([i.capitalize()for i in user_data])
#
data = [109,17,1682,121,66]
print(])