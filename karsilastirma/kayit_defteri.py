# Döküm atölyesi sipariş kayıt defteri
#
# Her sipariş bir sözlüktür. Alanlar:
#   musteri      (str)   : Müşteri adı
#   telefon      (str)   : Müşteri telefonu
#   urun         (str)   : Ürün adı
#   adet         (int)   : Sipariş adedi
#   birim_fiyat  (float) : Bir ürünün fiyatı (TL)
#   tarih        (str)   : "YYYY-AA-GG" formatında sipariş tarihi
#
# Tutar ayrı bir alan olarak saklanmaz; gerektiğinde
# siparis["adet"] * siparis["birim_fiyat"] ile hesaplanır.

import math                          # "nan"/"inf" gibi geçersiz sayıları yakalamak için
from datetime import datetime, date  # Tarih doğrulama ve bugünün tarihi için

siparisler = [
    {
        "musteri": "Yılmaz Makine",
        "telefon": "0212 555 10 20",
        "urun": "Pik döküm kasnak",
        "adet": 40,
        "birim_fiyat": 185.50,
        "tarih": "2026-11-24",
    },
    {
        "musteri": "Demir Otomotiv",
        "telefon": "0224 444 30 40",
        "urun": "Alüminyum pompa gövdesi",
        "adet": 120,
        "birim_fiyat": 72.25,
        "tarih": "2026-11-28",
    },
]


def kayit_ekle(defter, musteri, telefon, urun, adet, birim_fiyat, tarih):
    # Gelen bilgilerle yeni bir sipariş sözlüğü oluştur
    yeni_kayit = {
        "musteri": musteri,          # Müşteri adı
        "telefon": telefon,          # Müşteri telefonu
        "urun": urun,                # Ürün adı
        "adet": adet,                # Sipariş adedi
        "birim_fiyat": birim_fiyat,  # Birim fiyat (TL)
        "tarih": tarih,              # "YYYY-AA-GG" formatında tarih
    }
    defter.append(yeni_kayit)  # Kaydı parametre olarak gelen listeye ekle
    return yeni_kayit          # Eklenen kaydı geri döndür


def tutar_hesapla(kayit):
    return kayit["adet"] * kayit["birim_fiyat"]  # Tutar = adet × birim fiyat


def listele(defter):
    if not defter:                    # Liste boşsa
        print("Henüz kayıt yok.")     # Bilgi mesajı ver
        return                        # Listelenecek bir şey yok, çık
    for sira, kayit in enumerate(defter, start=1):  # 1'den başlayan sıra numarasıyla dolaş
        tutar = tutar_hesapla(kayit)                # Siparişin tutarını hesapla
        print(
            f"{sira}. {kayit['musteri']} | "        # Sıra no ve müşteri
            f"{kayit['telefon']} | "                # Telefon
            f"{kayit['urun']} | "                   # Ürün
            f"{kayit['adet']} adet | "              # Adet
            f"{kayit['birim_fiyat']:.2f} TL | "     # Birim fiyat, 2 ondalık
            f"{kayit['tarih']} | "                  # Tarih
            f"Tutar: {tutar:.2f} TL"                # Tutar, 2 ondalık
        )


def filtrele(defter, baslangic_tarihi):
    sonuc = []                                   # Eşleşen kayıtlar için yeni boş liste
    for kayit in defter:                         # Defterdeki her kaydı dolaş
        if kayit["tarih"] >= baslangic_tarihi:   # "YYYY-AA-GG" metinleri kronolojik sıralanır
            sonuc.append(kayit)                  # Uyan kaydı yeni listeye ekle
    return sonuc                                 # Orijinal listeye dokunmadan sonucu döndür


def ozet(defter):
    if not defter:                                    # Defter boşsa
        return None                                   # Bölme ve max hatası olmasın diye None döndür
    toplam = 0                                        # Toplam ciro için başlangıç değeri
    for kayit in defter:                              # Her siparişi dolaş
        toplam += tutar_hesapla(kayit)                # Siparişin tutarını toplama ekle
    return {
        "toplam_ciro": toplam,                        # Tüm siparişlerin toplam tutarı
        "ortalama_tutar": toplam / len(defter),       # Sipariş başına ortalama tutar
        "en_buyuk_siparis": max(defter, key=tutar_hesapla),  # En yüksek tutarlı sipariş
    }


def metin_al(mesaj):
    while True:                                   # Geçerli metin gelene kadar tekrar sor
        giris = input(mesaj).strip()              # Girişi al, baştaki/sondaki boşlukları at
        if giris:                                 # Boş değilse
            return giris                          # Temizlenmiş metni döndür
        print("Bu alan boş bırakılamaz.")         # Boşsa uyar, döngü tekrar sorar


def tam_sayi_al(mesaj):
    while True:                                   # Geçerli sayı gelene kadar tekrar sor
        try:                                      # Dönüştürme hatasını yakalamak için
            sayi = int(input(mesaj))              # Girişi tam sayıya çevir
        except ValueError:                        # Tam sayı değilse
            print("Lütfen bir tam sayı girin.")   # Uyar
            continue                              # Başa dön, tekrar sor
        if sayi >= 1:                             # 1 veya daha büyükse
            return sayi                           # Geçerli sayıyı döndür
        print("Değer en az 1 olmalı.")            # 1'den küçükse uyar, tekrar sor


def ondalik_al(mesaj):
    while True:                                   # Geçerli sayı gelene kadar tekrar sor
        giris = input(mesaj).replace(",", ".")    # Virgülü noktaya çevir ("48,75" → "48.75")
        try:                                      # Dönüştürme hatasını yakalamak için
            sayi = float(giris)                   # Girişi ondalıklı sayıya çevir
        except ValueError:                        # Sayı değilse
            print("Lütfen bir sayı girin (ör. 48,75).")  # Uyar
            continue                              # Başa dön, tekrar sor
        if math.isfinite(sayi) and sayi > 0:      # "nan"/"inf" değilse ve 0'dan büyükse
            return sayi                           # Geçerli sayıyı döndür
        print("Değer 0'dan büyük bir sayı olmalı.")  # 0, negatif, nan veya inf ise uyar


def tarih_al(mesaj):
    while True:                                   # Geçerli tarih gelene kadar tekrar sor
        giris = input(mesaj).strip()              # Girişi al, boşlukları at
        if not giris:                             # Boş bırakıldıysa
            return date.today().strftime("%Y-%m-%d")  # Bugünün tarihini döndür
        try:                                      # Biçim hatasını yakalamak için
            tarih = datetime.strptime(giris, "%Y-%m-%d")  # Biçimi ve tarihin gerçekliğini kontrol et
        except ValueError:                        # Biçim yanlışsa veya tarih yoksa (ör. 2026-02-30)
            print("Tarih YYYY-AA-GG biçiminde olmalı (ör. 2026-11-30).")  # Uyar
            continue                              # Başa dön, tekrar sor
        return tarih.strftime("%Y-%m-%d")         # Sıfırlı biçimde döndür ("2026-1-5" → "2026-01-05")


def menu():
    try:                                          # Ctrl+C ve Ctrl+D'yi yakalamak için
        while True:                               # 0 seçilene kadar menüyü göster
            print()                               # Menüden önce boş satır
            print("1) Sipariş ekle  2) Siparişleri listele  3) Tarihe göre filtrele  4) Özet  0) Çıkış")  # Seçenekler
            secim = input("Seçiminiz: ").strip()  # Seçimi al, boşlukları at

            if secim == "1":                      # Sipariş ekleme
                musteri = metin_al("Müşteri: ")   # Müşteri adını al
                telefon = metin_al("Telefon: ")   # Telefonu al
                urun = metin_al("Ürün: ")         # Ürün adını al
                adet = tam_sayi_al("Adet: ")      # Adedi al
                birim_fiyat = ondalik_al("Birim fiyat (TL): ")          # Birim fiyatı al
                tarih = tarih_al("Tarih (YYYY-AA-GG, boş = bugün): ")   # Tarihi al
                kayit = kayit_ekle(siparisler, musteri, telefon, urun, adet, birim_fiyat, tarih)  # Deftere ekle
                print(f"Eklendi: {kayit['musteri']} | {kayit['telefon']} | {kayit['urun']} | {kayit['adet']} adet | "
                      f"{kayit['birim_fiyat']:.2f} TL | {kayit['tarih']}")  # Eklenen kaydı göster
                print(f"Tutar: {tutar_hesapla(kayit):.2f} TL")             # Kaydın tutarını göster

            elif secim == "2":                    # Listeleme
                listele(siparisler)               # Tüm siparişleri yazdır

            elif secim == "3":                    # Tarihe göre filtreleme
                baslangic = tarih_al("Başlangıç tarihi (YYYY-AA-GG, boş = bugün): ")  # Tarihi al
                sonuc = filtrele(siparisler, baslangic)  # Bu tarih ve sonrasını süz
                if sonuc:                         # Eşleşen kayıt varsa
                    listele(sonuc)                # Onları yazdır
                else:                             # Hiç kayıt yoksa
                    print("Bu tarihten itibaren sipariş yok.")  # Filtreye özel mesaj

            elif secim == "4":                    # Özet
                sonuc = ozet(siparisler)          # Özeti hesapla
                if sonuc is None:                 # Defter boşsa
                    print("Henüz kayıt yok.")     # Bilgi ver
                else:                             # Kayıt varsa
                    en_buyuk = sonuc["en_buyuk_siparis"]                        # En büyük siparişi al
                    print(f"Toplam ciro: {sonuc['toplam_ciro']:.2f} TL")        # Toplam ciro
                    print(f"Ortalama tutar: {sonuc['ortalama_tutar']:.2f} TL")  # Ortalama tutar
                    print(f"En büyük sipariş: {en_buyuk['musteri']} - {en_buyuk['urun']} "
                          f"({tutar_hesapla(en_buyuk):.2f} TL)")               # En büyük sipariş

            elif secim == "0":                    # Çıkış
                print("Çıkış yapıldı.")           # Veda mesajı
                break                             # Döngüyü bitir

            else:                                 # Menüde olmayan seçim (9, harf, boş)
                print("Geçersiz seçim")           # Uyar, döngü menüyü tekrar gösterir
    except (KeyboardInterrupt, EOFError):         # Ctrl+C veya Ctrl+D (giriş akışı bitti)
        print()                                   # İmleci yeni satıra al
        print("Çıkış yapıldı.")                   # Hata yığını göstermeden kapan


if __name__ == "__main__":
    menu()  # Dosya doğrudan çalıştırılınca menüyü başlat
