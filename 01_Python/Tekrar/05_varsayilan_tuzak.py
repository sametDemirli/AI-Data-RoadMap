def islem_kaydet(islem, gecmis=[]):
    gecmis.append(islem)
    return gecmis

def islem_kaydet_dogru(islem,gecmis=None):
    if gecmis is None:
        gecmis=[]
    gecmis.append(islem)
    return gecmis

ali = islem_kaydet("Ali: 500 TL yatırdı.")
print(ali)

ayse=islem_kaydet("Ayse: 200 TL çekti")
print(ayse)
print(ali is ayse)

ahmet = islem_kaydet_dogru("Ahmet: 500 TL yatırdı.")
print(ahmet)

hatice = islem_kaydet_dogru("Hatice: 200 TL çekti")
print(hatice)
print(ahmet is hatice)

#anladım islem kaydı tutuluyor bu sayede eğer iki islemi ayni gecmiste tutacaksak 

mehmetin_islemleri=[]
islem_kaydet_dogru("Mehmet: 100 TL çekti",mehmetin_islemleri)
islem_kaydet_dogru("Mehmet: 500 TL yatırdı",mehmetin_islemleri)
print(mehmetin_islemleri)