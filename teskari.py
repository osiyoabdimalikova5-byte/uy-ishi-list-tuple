sonlar=[]

n=int(input("Nechta son kiritasiz: "))

for i in range(n):
    son=int(input("Son kiriting: "))
    sonlar.append(son)

print("Teskari tartib:",sonlar[::-1])

sonlar.sort()
print("O'sish tartibida:",sonlar)

sonlar.sort(reverse=True)
print("Kamayish tartibida:",sonlar)