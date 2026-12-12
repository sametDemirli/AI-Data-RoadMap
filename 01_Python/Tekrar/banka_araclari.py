def bakiye_durumu(bakiye):
    if bakiye<0:
        return "Borçlu"
    elif bakiye>0:
        return "Alacaklı"
    else: 
        return "Bakiye yok"

def para_cek(bakiye,tutar):
    if tutar<=0:
        raise ValueError("Tutar pozitif olmalı.")
    elif tutar>bakiye:
        raise ValueError("Yetersiz bakiye.")
    else:
        bakiye-=tutar
        return bakiye

