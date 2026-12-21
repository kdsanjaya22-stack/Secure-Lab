import hashlib 
from Generator.pass_generator import generate_password

def hashing(password) :
    ##merubah password menjadi bytes lalu hasilnya dihash  dengan sha256 setelah itu di hexadesimal
    hasil = hashlib.sha256(password.encode()).hexdigest()
   
    return hasil

def generate_salt() :
    salt = (generate_password(64,False,True,True,False))
    
    return salt

def hashin_password(password,salt):
    hasil = hashlib.scrypt(
                password.encode("utf-8"),
                salt=salt.encode("utf-8") ,
                n=2**14,
                r=8,
                p=1,
                dklen=32
            ).hex()
    return hasil

def check_hash(password,salt,db_password) :
    if hashin_password(password,salt) == db_password :
        return True
    else :
        return False

