#import flask
from flask import Flask , render_template, request, session, redirect, url_for, redirect
from analyzer.kekuatan import analis_kekuatan,check_status
from hasher.hash_generator import hashing
from Generator.pass_generator import generate_password
from login.auth import validasi_login,register,validasi_register,login
import pymysql

#memberi tau modul utama
app = Flask(__name__)
app.secret_key = 'QhR{s#1a?AvS@5D)9}]5^lUuM.AK]s()`c2LzaQS8Q^"&=pHnPMU4c38MHaZ}9JF0'

# Fungsi untuk membuat koneksi ke MySQL XAMPP
def get_db_connection():
    return pymysql.connect(
        host='localhost',
        user='root',        # User bawaan XAMPP
        password='',        # Kosongkan jika password root XAMPP tidak diubah
        database='db_belajar',
        cursorclass=pymysql.cursors.DictCursor # Agar hasil query berbentuk dictionary
    )

#kalau masuk ke url root
@app.route("/",methods=["GET","POST"] ) 
def home():


    #kalau ada post
    if request.method == "POST" :
        
        ##ngamil key setiap post
        action = request.form.get("action")

        if action == "register" :
            username = request.form.get('username')
            password = request.form.get('password')

         
            validasi = validasi_register(username,password)
            if  validasi is True :
                register(username,password)
                hasil = "Sukses,silahkan lanjut login"
            else :
                hasil = validasi

                
            return render_template("register.html",
                                   hasil = hasil)


        if action == "login" :
            username = request.form.get('username')
            password = request.form.get('password')

            validasi = validasi_login(username,password)
            if validasi :
               status,teks = login(username,password)
               if status == "True" :
                    session["username"] = username

                    return render_template("index.html")
               else :
                    return render_template("login.html",
                                            hasil = teks) 
            else :
                hasil = validasi
                return render_template("register.html",
                                        hasil = hasil)                 



        if action == "strenght" :
            ##mengambil key password dari form html
            password = request.form["password"]
            panjang,skor = analis_kekuatan(password)
            status = check_status(skor)
            return render_template(
                "strenght.html",
                password = password,
                panjang = panjang,
                skor = skor,
                status = status,
            )


        elif action == "hasher" :
            password = request.form["password"]
            hasher = hashing(password)
            return render_template('hasher.html',
                                   hasher = hasher
                                   )

        elif action == "generator" :
            panjang = int(request.form.get("pnjngPASS")) 
            uppercase = request.form.get("CBXupcase") is not None
            lowercase = request.form.get("CBXlowcase") is not None
            number = request.form.get("CBXnumber") is not None
            symbol = request.form.get("CBXsymbol") is not None

            password = generate_password(panjang,uppercase,lowercase,number,symbol)

            return render_template("generator.html",
                                   password = password
                                   )
    else:
        if "username" not in session:
            return render_template("login.html")
        else :
            return render_template("index.html")

         

    #menge render html di folder template
@app.route("/login")
def html_login() :
    return render_template("login.html")

@app.route("/register")
def html_register() :
    return render_template("register.html")

@app.route("/logout")
def logout() :
    session.clear()
    return render_template("login.html")

@app.route("/strenght")
def html_strenght() :
    if "username" not in session:
        return render_template("login.html")    
    return render_template("strenght.html")

@app.route("/generator")
def html_generator() :
   
    return render_template("generator.html")

@app.route("/hasher")
def html_hasher() :
    if "username" not in session:
        return render_template("login.html")    
    return render_template("hasher.html")


#kalau nayalain dari app.py makan masuk debug/nyalain server
if __name__ == "__main__" :
    app.run(debug=True)