from banka_araclari import para_cek

#print(bakiye_durumu(500))

#print(para_cek(1000,5000))

if __name__=="__main__":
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