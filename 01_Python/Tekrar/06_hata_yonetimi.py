#tutar=int(input("Tutar girin: "))
#print(1000/tutar)

#Çıktı tahmini 
#100 girilirse çıktı 10 olur
#0 girilirse 0 bölme hatası verir
#abc girilirse değer hatası verir 

try:
    tutar=int(input("Tutar girin: "))
    print(1000/tutar)
except ValueError as e:
    print("Lütfen sayı girin..!",e)
except ZeroDivisionError as e:
    print("Sıfıra bölüm hatası..!",e)
#NameError benim hatam kullanıcıya mesaj gösterilmez hata tipi belirlenip düzeltili
#except NameError as e:
 #   print("Sözdizimi Hatası..!",e)
except Exception as e:
    print("Beklenmeyen hata:",type(e).__name__,e)