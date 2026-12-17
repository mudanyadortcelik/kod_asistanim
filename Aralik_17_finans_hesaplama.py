sepet_tutari=float(input("Lütfen mevcut sepet tutarını girin(TL)"))
kullanici_yasi=int(input("Lütfen yaşınızı girin"))

kupon_kod_aktif_mi=True

indirim_onaylandi_mi=kupon_kod_aktif_mi and (kullanici_yasi>=18 or sepet_tutari>500)

print("Birleşik şart sağlandı mı? ",indirim_onaylandi_mi)

if indirim_onaylandi_mi :
    indirim_miktari=sepet_tutari*0.10
    odenecek_tutar=sepet_tutari-indirim_miktari

    print("tebrikler")
    print("ödenecek tutar",odenecek_tutar)
else:
    print("şartlar sağlanmadı, tutar : ",sepet_tutari)