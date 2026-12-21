
import secrets
import string

def generate_password(panjang, uppercase, lowercase, number, symbol):

    kategori = []
    pasword = []

    if uppercase:
        kategori.append(string.ascii_uppercase)

    if lowercase:
        kategori.append(string.ascii_lowercase)

    if number:
        kategori.append(string.digits)

    if symbol:
        kategori.append(string.punctuation)

    if not panjang :
        return "isi dulu panjang digit nya"
    if not kategori:
        return " gak aman"

    if panjang < 8:
        return " min 8 karakter"

    if panjang > 64:
        return " max 64 karakter"

    for huruf in kategori:
        pasword.append(secrets.choice(huruf))

    seluruh_huruf = "".join(kategori)

    while len(pasword) < panjang:
        pasword.append(secrets.choice(seluruh_huruf))

    secrets.SystemRandom().shuffle(pasword)

    return "".join(pasword)

