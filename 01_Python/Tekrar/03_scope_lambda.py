oran = 0.05              # global

def faiz(tutar):
    sonuc = tutar * oran # local; global oran'ı okuyabiliyor
    return sonuc

#print(sonuc) # hata verir 
print(faiz(1000))

musteriler = [("Ali", 1500), ("Ayse", -200), ("Can", 0)]
kucukten_buyuge=sorted(musteriler, key=lambda m: m[1])#Her müşteri tuple'ının 1. indeksteki elemanını kullan 
buyukten_kucuge=sorted(musteriler,key=lambda m:m[1],reverse=True)

print("Orjinal liste: ", musteriler)
print("küçükten büyüğe: ",kucukten_buyuge)
print("büyükten küçüğe: ",buyukten_kucuge)

komisyon_lambda= lambda tutar,oran=0.01: tutar*oran

print("Varsayılan oran ile: ",komisyon_lambda(5000))
print("Oranı değiştirerek: ",komisyon_lambda(5000,0.02))
print("İsim ile: ",komisyon_lambda(oran=0.05,tutar=5000))