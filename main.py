#1
a = range(1,21,2)
for qol in a:
    print(qol)
#2
summa = 0
for i in range(5):
    a = int(input(f'{i+1}-Son kiriting: '))
    summa += a
print('Summasi: ', summa)
#3
a=input("Matn kiriting: ")
unli="aeiouAEIOU"
for qol in a:
    if qol in unli:
        print(qol)
#4
a = int(input("Son kiriting: "))
b = 1
for i in range(1, a + 1):
    b *= i
print(f"{a} sonining faktoriali: {b}")
#5
a=int(input("Son kiriting: "))
for qol in a:
    if qol > 0:
        print(qol)