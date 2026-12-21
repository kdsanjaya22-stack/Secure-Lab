import pymysql
from hasher.hash_generator import generate_salt,hashin_password,check_hash




def get_connection():
    connection = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="login_page",
        charset="utf8mb4",
        ##ubah hasil ke dict
        cursorclass=pymysql.cursors.DictCursor
    )

    return connection

def get_user_by_username(username):
    connection = get_connection()
  
    try:
        ##membuat cursor untuk menjalankan sql
        with connection.cursor() as cursor:
            sql = "SELECT id, username, password FROM users WHERE username = %s"
            
            cursor.execute(sql, (username,))
            ##ambil 1 baris hasil sql
            user = cursor.fetchone()

            return user
    except :
        return "ada yg salah"
    finally:
        connection.close()

def register(username,password):
    connection = get_connection()
    salt = generate_salt()
    password_hash = hashin_password(password,salt)
    

    try:
        ##membuat cursor untuk menjalankan sql
        with connection.cursor() as cursor:
            sql = "insert into users(username,password,salt) values(%s,%s,%s)"
            
            cursor.execute(sql, (username,password_hash,salt))
        connection.commit()

        return True
    
    except Exception as error:
        ## kembali ke semula
        connection.rollback()
        print("Errornya :", error)
       
        return False
    
    finally:
        connection.close()




def validasi_register(username,password) :
    if not username or not password :
        return "Keduanya Wajib DIisi"
    elif len(username) > 55 :
        return "Username Max 55 digit"
    elif get_user_by_username(username) is not None:
        return "Username Sudah dipakai"
    return True


def validasi_login(username,password) :
    if not username or not password :
        return "Keduanya Wajib DIisi"
    elif len(username) > 55 :
        return "Username Max 55 digit"
    return True

def tambah_failed_attempts(username):
    connection = None

    try:
        connection = get_connection()

        with connection.cursor() as cursor:
            sql = "update users set failed_attempts = failed_attempts + 1 where username = %s"

            cursor.execute(sql, (username,))

            connection.commit()
            hasil = True,"sukses"

            return hasil

    except Exception as error:
        connection.rollback()
        print("Login error:", error)
        return False,error

    finally:
        if connection is not None:
            connection.close()


def login(username, password):
    connection = None

    try:
        connection = get_connection()

        with connection.cursor() as cursor:
            sql = "SELECT id, username, password, salt FROM users WHERE username = %s"

            cursor.execute(sql, (username,))

            user = cursor.fetchone()

            if user is None:
                return False,"Acc tidak ditemukan"

            hasil = check_hash(
                        password,
                        user["salt"],
                        user["password"]
                    )
            if hasil :
                return True,"sukses"
            else:
                tambah_failed_attempts(username)
                return False,"Username / Password tidak cocok"

    except Exception as error:
        print("Login error:", error)
        return False

    finally:
        if connection is not None:
            connection.close()


def login_lock_calculation(locklevel) :
    lock_durations = [
    5,    
    10,   
    60,    
    720    
    ]
    duration = lock_durations[locklevel]  
    return duration

def lock  
# def hasil_database(username,password) :
#     if validasi_login(username,password) == "True" :
#         hasil = get_user_by_username_password(username,password) 
        

        
