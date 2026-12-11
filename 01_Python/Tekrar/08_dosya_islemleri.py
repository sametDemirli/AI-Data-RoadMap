with open("islemler.txt","w",encoding="utf-8")as f:
    f.write("Ali,500,+\n")
    f.write("Ayse,100,-\n")
    f.write("Can,200,+\n")

with open("islemler.txt", "r", encoding="utf-8") as f:
    net_deger=0
    toplam=0
    for satir in f:
        ad,tutar,tur=satir.strip().split(",")
        toplam+=int(tutar)

        if tur=="+":
            net_deger+=int(tutar)
        else:
            net_deger-=int(tutar)

        print(f"{ad}: {tutar} TL ({tur})")

    print("işlem yapılan toplam miktar: ",toplam,"\nişlem yapılan net miktar: ",net_deger)
