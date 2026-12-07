import random
import string

def generate_password(length=12):
    if length <8:
        raise ValueError("Şifrə ən azı 8 simvol olmalıdır.")

    upper = string.ascii_uppercase
    lower = string.ascii_lowercase
    digits = string.digits
    symbols = string.punctuation

    password_characters=[
        random.choice(upper),
        random.choice(lower),
        random.choice(digits),
        random.choice(symbols)
    ]

    all_characters = upper + lower + digits + symbols
    for i in range(length - 4):
        password_characters.append(random.choice(all_characters))

    random.shuffle(password_characters)
    return ''.join(password_characters)

try:
    sifrenin_uzunlugu = int(input("Şifrə uzunluğunu daxil edin (ən azı 12 simvol): "))
    sifre=generate_password(sifrenin_uzunlugu)
    print("Yaradılmış şifrə:", sifre)
except ValueError as ex:
    print(ex)