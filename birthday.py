from datetime import date
while True:
    tarix=input("Doğum tarixinizi daxil edin (GG-AA-İİİİ): ")
    if (
        len(tarix) == 10
        and tarix[2] == "."
        and tarix[5] == "."
        and tarix[:2].isdigit()
        and tarix[3:5].isdigit()
        and tarix[6:10].isdigit()
    ):
        gun=int(tarix[:2])
        ay=int(tarix[3:5])
        il=int(tarix[6:10])
        try:
            dogum=date(il, ay, gun)
            break
        except ValueError:
            print("Daxil etdiyiniz tarix yanlışdır. Zəhmət olmasa düzgün tarix daxil edin.")
    else:
        print("Daxil etdiyiniz tarix formatı yanlışdır. Zəhmət olmasa GG-AA-İİİİ formatında daxil edin.")
bugun=date.today()

yas=bugun.year-dogum.year
if (bugun.month, bugun.day) < (dogum.month, dogum.day):
    yas=yas-1

yasananGun=(bugun-dogum).days

adGunu=date(bugun.year, dogum.month, dogum.day)
if adGunu<bugun:
    adGunu=date(bugun.year+1, dogum.month, dogum.day)
qalanGun=(adGunu-bugun).days

hefteGunleri=["Bazar", "Bazar ertəsi", "Çərşənbə axşamı", "Çərşənbə", "Cümə axşamı", "Cümə", "Şənbə"]

hefteGunu=hefteGunleri[dogum.weekday()]

print("Yaşınız: ", yas)
print("Yaşadığınız günlərin sayı: ", yasananGun)
print("Növbəti ad gününüzə qalan günlərin sayı: ", qalanGun)
print("Doğulduğunuz həftə günü: ", hefteGunu)