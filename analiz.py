import csv
from datetime import date, timedelta

with open("faizler.csv", encoding="utf-8") as dosya:
    satirlar = sorted(csv.DictReader(dosya), key=lambda satir: satir["tarih"])

farklar = []
for i in range(1, len(satirlar)):
    onceki = satirlar[i - 1]
    simdiki = satirlar[i]

    # Haftaları pazartesilerine göre karşılaştır: tatilde gözlem günü değişebilir.
    eski_gun = date.fromisoformat(onceki["tarih"])
    yeni_gun = date.fromisoformat(simdiki["tarih"])
    eski_hafta = eski_gun - timedelta(days=eski_gun.weekday())
    yeni_hafta = yeni_gun - timedelta(days=yeni_gun.weekday())
    if (yeni_hafta - eski_hafta).days != 7 or not onceki["faiz"] or not simdiki["faiz"]:
        continue

    fark = round(float(simdiki["faiz"]) - float(onceki["faiz"]), 2)
    farklar.append((onceki["tarih"], simdiki["tarih"], fark))
    print(f"{onceki['tarih']} → {simdiki['tarih']}: {fark:+.2f} yüzde puan")

if farklar:
    baslangic, bitis, en_buyuk = max(farklar, key=lambda sonuc: abs(sonuc[2]))
    print(f"\nEn büyük değişim: {baslangic} → {bitis}, {en_buyuk:+.2f} yüzde puan")
else:
    print("Karşılaştırılabilecek iki ardışık hafta yok.")
