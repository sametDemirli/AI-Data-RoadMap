def toplam_bakiye(*bakiyeler):
    print(type(bakiyeler))
    return sum(bakiyeler)


a=toplam_bakiye(1,2,3)
b=toplam_bakiye(1,2,3,4,5)

print(a)
print(b)

def musteri_bilgisi(**bilgiler):
    for anahtar,deger in bilgiler.items():
        print(f"{anahtar}: {deger}")

def ekle(x, liste=[]):
    liste.append(x)
    return liste

def dogru_ekle(x,liste=None):
    if liste==None:# çalışıyor ama doğru kullanım liste is None olmalıydı
        liste=[]
    liste.append(x)
    return liste

musteri_bilgisi(ad="Ali", sehir="Ankara", bakiye=1500)
musteri_bilgisi(ad="Can", meslek="Mühendis", yas=30, kredi_notu=1450)



#!!!!HATALI taraf dogru_ekle yerine yine ekle çağırmışım
print("yanlış fonksiyonla listeye 1 ekle: ",ekle(1))
print("yanlış fonksiyonla listeye 2 ekle: ",ekle(2))
#çıktı tahminim ikisini de sanki ayrı listede oluşturulacak beklenen çıktı [1,2] iken [2] olacak ikinci print de 

print("Doğru fonksiyonla listeye 1 ekle",ekle(1))
print("Doğru fonksiyonla listeye 2 ekle",ekle(2))
#bunda beklenen çıktı verir işte

#DOĞRUSU 
print("yanlış fonksiyonla listeye 1 ekle: ",ekle(1))
print("yanlış fonksiyonla listeye 2 ekle: ",ekle(2))

print("Doğru fonksiyonla listeye 1 ekle",dogru_ekle(1))
print("Doğru fonksiyonla listeye 2 ekle",dogru_ekle(2))

sepet = []
dogru_ekle(1, sepet)
dogru_ekle(2, sepet)
print(sepet)

#ekle ve dogru_ekle farklı bi ödevde pekiştirilecek