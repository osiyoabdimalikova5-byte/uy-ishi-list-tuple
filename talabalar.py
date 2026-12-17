talabalar=[("Ali",85), ("Vali",92), ("Aziza",78)]

for ism, ball in talabalar:
    print(ism, "-", ball)

eng_yuqori_ball=0
eng_yuqori_ism=""
yigindi=0

for ism, ball in talabalar:
    yigindi+=ball

    if ball>eng_yuqori_ball:
        eng_yuqori_ball=ball
        eng_yuqori_ism=ism
ortacha=yigindi/len(talabalar)

print("Eng yuqori ball egasi:",eng_yuqori_ism)
print("Eng yuqori ball:",eng_yuqori_ball)
print("O'rtacha ball:",ortacha)