def para_cek(bakiye,tutar):
    if tutar<=0:
        raise ValueError("Tutar pozitif olmalı.")
    elif tutar>bakiye:
        raise ValueError("Yetersiz bakiye.")
    else:
        bakiye-=tutar
        return bakiye

try:
    tutar=int(input("Çekmek istediğiniz tutarı girin: "))
    print("Çekilmek istenen tutar :",tutar)
    bakiye=para_cek(1000,tutar)
except ValueError as e:
    print(e)
except Exception as e:
    print("Beklenmeyen hata..!",e)
else:
    print("yeni bakiye: ",bakiye)
finally:
    print("İşlem sonlandı")
#ÇIKTI TAHMİNİ
#200 için sorunsuz çalışır 
#5000 için yetersiz bakiye der
#-50 için tutar pozitif olmalı der
#abc için Value error hata mesajını verir