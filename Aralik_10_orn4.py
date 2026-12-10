# Python, aynı öncelikteki çarpma ve bölme işlemlerini soldan sağa değerlendirir.
kilo=70.0
boy=1.75
hatali_vki=kilo / boy * boy
print("hatalı hesaplama", hatali_vki) # 70.0

dogru_vki=kilo / (boy*boy)
print("doğru hesaplama", dogru_vki)