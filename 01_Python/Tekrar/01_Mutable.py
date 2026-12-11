a=[1,2,3,4]
b=a 
c=a.copy()

print("a adresi: ",id(a))# a adesini yazdır
print("b adresi: ",id(b))#b adresini yazdır
print("c adresi: ",id(c))
print(a is c, a is b)# a is b id(a)==id(b)

b.append(5)#b 5 ekle

print("b listesi: ",b)# b yazdır
print("a listesi: ",a)# a yazdır
print("c listesi: ",c)# c yazdr

x=5
y=x
print("y adresi: ",id(y))#şu an adresleri aynı çıkacak 
y+=1

print("x adresi: ", id(x))
print("y adresi: ",id(y))

print("x=",x)
print("y=",y)

#beklediğim çıktı a adresi ile b adresi aynı c adresi onlaradan farklı
#b 5 eklendiğinde a ya eklenir c eklenmez 
#x ile y adresleri farklıdır yazdırırken x=5 y=6 yazdırır 

#list mutable int immutable olduğu için böyle olur 