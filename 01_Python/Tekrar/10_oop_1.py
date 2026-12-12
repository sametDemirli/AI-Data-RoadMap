class Hesap:
    def __init__(self,sahip,bakiye):
        self.sahip=sahip
        self.bakiye=bakiye

ali=Hesap("Ali",1500)
ayse=Hesap("Ayse",5000)

print(f"1. hesap sahibi: {ali.sahip}, bakiyesi: {ali.bakiye}")
print(f"2. hesabın sahibi: {ayse.sahip}, bakiyesi: {ayse.bakiye}")

ali.bakiye=2000
#ayse.bakiye=3000

print(f"1. hesap sahibi: {ali.sahip}, bakiyesi: {ali.bakiye}")
print(f"2. hesabın sahibi: {ayse.sahip}, bakiyesi: {ayse.bakiye}")

print(f"{ali.sahip} ile {ayse.sahip} adresleri aynı mı {ali is ayse}")