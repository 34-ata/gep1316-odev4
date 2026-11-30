# kayit_defteri.py fonksiyonlarının testleri
# Çalıştırmak için: python3 test_kayit_defteri.py

from kayit_defteri import siparisler, kayit_ekle, tutar_hesapla, listele, filtrele, ozet  # Test edilecekler

# kayit_ekle testi
eklenen = kayit_ekle(siparisler, "Kaya İnşaat", "Bronz burç", 25, 48.75, "2026-11-30")  # Örnek kayıt ekle
print("Kayıt sayısı:", len(siparisler))  # 2 örnek + 1 yeni = 3 olmalı
print("Eklenen kayıt:", eklenen)         # Eklenen sözlüğü göster
print()                                  # Boş satır

# listele testi
listele(siparisler)                      # Tüm siparişleri listele
print()                                  # Boş satır
listele([])                              # Boş liste: "Henüz kayıt yok." çıkmalı
print()                                  # Boş satır

# filtrele testi
listele(filtrele(siparisler, "2026-11-28"))  # 28 Kasım ve sonrası: 2 kayıt çıkmalı
print("2026-12-01 sonrası kayıt sayısı:", len(filtrele(siparisler, "2026-12-01")))  # 0 olmalı
print("Orijinal liste uzunluğu:", len(siparisler))  # Hâlâ 3 olmalı (değişmedi)
print()                                  # Boş satır

# ozet testi
sonuc = ozet(siparisler)                 # Dolu defterin özetini al
en_buyuk = sonuc["en_buyuk_siparis"]     # En büyük siparişi ayrı değişkene al
print(f"Toplam ciro: {sonuc['toplam_ciro']:.2f} TL")        # 17308.75 olmalı
print(f"Ortalama tutar: {sonuc['ortalama_tutar']:.2f} TL")  # 5769.58 olmalı
print(f"En büyük sipariş: {en_buyuk['musteri']} - {en_buyuk['urun']} "
      f"({tutar_hesapla(en_buyuk):.2f} TL)")               # Demir Otomotiv, 8670.00 olmalı
print("Boş defter özeti:", ozet([]))     # None olmalı
