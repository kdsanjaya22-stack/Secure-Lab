def analis_kekuatan(password) :
    skor = 0
    panjang = len(password)
    #panjang
    
    #panjang
    if panjang > 8 :
        skor += 1
 
    #Besar
    for huruf in password :
        if huruf.isupper() == True :
            skor += 1
            break

    #kecil
    for huruf in password :
        if huruf.islower() == True :
            skor += 1
            break

    #angka
    for huruf in password :
        if huruf.isdigit() == True :
            skor += 1
            break

    #huruf special
    for huruf in password :
        if huruf in "!@#$%^&*" :
            skor += 1
            break
        

    return panjang,skor

def check_status(skor) :
        ##status
    if skor <= 2  :
        status = "Lemah"
    elif skor <= 4:
        status = "Sedang"   
    elif skor > 4 :
        status = "Tinggi"
    return status
