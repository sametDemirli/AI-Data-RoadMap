#Çıktı tahmini:
#Ali kişisinin bakiyesi: 0.
#Ali kişisinin bakiyesi: 500.
#Ali kişisinin bakiyesi: 200.
#ilk try bloğu: 
#Yetersiz Bakiye. çıktısı verecek
#tekrardan bakiye sorgula dedik bakiye bilgisini kornumuş olması gerek 200 olarak
#2. try bloğunda Tutar pozitif olmalı çıktısı beklenir 
#try blokları sonunda işlem sonlandı çıktısının yanı sıra  
# 42 ve 54 satırlardaki gibi fonksiyon çağırsaydık 
# (ilk çağrıyı yorum satırı yaparak) 
# Beklenmeyen hata: atributeerror diye tahmin ediyorum
#tahmin yanlış attribute error nesnede olayan özellik istendiğinde ortaya çıkar
#burada type error var
#print(ali) zannımca ekrana objenin bellek adresini yazdırır
#belki yanına özelliklerini de 
# erişebildiği metotları değişkenleri vs yazdırabilir tahminim bu yönde

class Hesap:
    def __init__(self,sahip,bakiye):
        self.sahip=sahip
        self.bakiye=bakiye

    def para_yatir(self,tutar):
        if tutar>0:
            self.bakiye+=tutar
        else:
            raise ValueError("Tutar pozitif olmalı.")

    def para_cek(self,tutar):
        if tutar<=0:
            raise ValueError("Tutar pozitif olmalı.")
        elif tutar>self.bakiye:
            raise ValueError("Yetersiz Bakiye.")
        else:
            self.bakiye-=tutar
            
    def bakiye_sorgula(self):
        print(f"{self.sahip} kişisinin bakiyesi: {self.bakiye}.")

ali=Hesap("Ali",0)
ali.bakiye_sorgula()
ali.para_yatir(500)
ali.bakiye_sorgula()
ali.para_cek(300)
ali.bakiye_sorgula()

try:
    ali.para_cek(1000)
    #ali.para_cek("abc")
except ValueError as e:
    print(e)
except Exception as e:
    print("Beklenmeyen hata: ",type(e).__name__,e)
finally:
    print("İşlem sonlandı.")

Hesap.bakiye_sorgula(ali)

try:
    ali.para_yatir(-500)
    #ali.para_yatir("abc")
except ValueError as e:
    print(e)
except Exception as e:
    print("Beklenmeyen hata: ",type(e).__name__,e)
finally:
    print("İşlem sonlandı.")

print(ali)