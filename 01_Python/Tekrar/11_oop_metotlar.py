class Hesap:
    def __init__(self,sahip,bakiye):
        self.sahip=sahip
        self.bakiye=bakiye

    def __str__(self):
        return f"{self.sahip}: {self.bakiye} TL."
        #print(f"{self.sahip}: {self.bakiye} TL.")#bu şekilde yazıldığında da ali nesnesi dümdüz çağrıldıpında ekrana içerideki çıktıyı verir fakat print içerisinde çağrıldığında print sonundaki \n yüzünden çıktı beklenen şekilde olmaz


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
ali.bakiye_sorgula()#Ali kişisinin bakiyesi: 0.
ali.para_yatir(500)
ali.bakiye_sorgula()#Ali kişisinin bakiyesi: 500.
ali.para_cek(300)
ali.bakiye_sorgula()#Ali kişisinin bakiyesi: 200.

try:
    ali.para_cek(1000)
    #ali.para_cek("abc")
except ValueError as e:
    print(e)#Yetersiz Bakiye. çıktısı verecek
except Exception as e:
    print("Beklenmeyen hata: ",type(e).__name__,e)#ali.para_cek("abc") olasydı buraya düşecek type error hatası verecekti
finally:
    print("İşlem sonlandı.")

Hesap.bakiye_sorgula(ali)#tekrardan bakiye sorgula dedik bakiye bilgisini kornumuş olması gerek 200 olarak

try:
    ali.para_yatir(-500)
    #ali.para_yatir("abc")
except ValueError as e:
    print(e)# Tutar pozitif olmalı çıktısı beklenir bu haldeyken
except Exception as e:
    print("Beklenmeyen hata: ",type(e).__name__,e)#ali.para_yatir("abc") metodu olsaydı buraya düşüp type error vereckti
finally:
    print("İşlem sonlandı.")

print(ali)#__str__metodu olmasa ali nesnesinin bellek adresi ve __name__ değişkeni değerini verecek
print(f"Hesap bilgisi: {ali}")#__str__ metodu çıktısını döndürür
print(hex(id(ali)))#ali nesnesinin belllek adersinin 16 lık olarak verir
print(ali is hex(id(ali)))#ali nesnesininin bellek adresi (yanında __name__ de gelir) ile adresini kıyaslar true döndürmesi bekliyorum
# __str__ metodu aktif değilken bu çıktıları bekliyorum aktifken ali nesnesi çağrıldığında o metod çağrılacağı için çıktılar değişir