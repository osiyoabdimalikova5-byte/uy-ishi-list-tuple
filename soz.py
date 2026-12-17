gap=input("Gap kiriting: ")

sozlar=gap.split()

print("So'zlar soni:",len(sozlar))

eng_uzun=max(sozlar, key=len)
print("Eng uzun so'z:",eng_uzun)

teskari=sozlar[::-1]
print("Teskari gap:", " ".join(teskari))