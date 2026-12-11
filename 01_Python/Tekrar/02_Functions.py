def komisyon(tutar, oran=0.01):
    return tutar * oran

def bakiye_durumu(bakiye):
    if bakiye<0:
        return "Borçlu"
    elif bakiye>0:
        return "Alacaklı"
    else: 
        return "Bakiye yok"

hesaplar={"Ali":1500,"Ayse":-200,"Can":0}

for ad,bakiye in hesaplar.items():
    #print(ad,":",bakiye_durumu(bakiye))
    print(f"{ad} kişisinin bakiye durumu: {bakiye_durumu(bakiye)}")

print(komisyon(5000))#varsayılan oranı kullan
print(komisyon(5000,0.02))#değerleri sırasıyla ver 
print(komisyon(oran=0.02,tutar=5000))# değerleri adlarıyla ver sırası önemsiz