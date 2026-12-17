juftlar=[]
n=int(input("Nechta son kiritasiz: "))

for i in range(n):
    son=int(input("Son kiriting: "))
    if son%2==0:
        juftlar.append(son)

print("Juft sonlar:",juftlar)
print("Juft sonlar soni:",len(juftlar))

if len(juftlar)>0:
    ortacha=sum(juftlar)/len(juftlar)
    print("O'rtachasi:",ortacha)
else:
    print("Juft son mavjud emas")