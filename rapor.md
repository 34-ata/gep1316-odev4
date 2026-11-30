# Döküm Atölyesi Sipariş Kayıt Defteri

## 1. Uygulamanın Tanımı

Bu uygulama, bir döküm atölyesinin siparişlerini kaydetmek için yazılmış komut satırı tabanlı bir sipariş defteridir. Her sipariş `musteri`, `urun`, `adet`, `birim_fiyat` ve `tarih` ("YYYY-AA-GG") alanlarından oluşan bir sözlüktür ve tüm siparişler bir listede tutulur; tutar ayrı bir alan olarak saklanmaz, gerektiğinde adet × birim fiyat ile hesaplanır. Uygulamada beş temel fonksiyon vardır: `kayit_ekle` yeni siparişi deftere ekler, `tutar_hesapla` bir siparişin tutarını döndürür, `listele` siparişleri numaralı olarak yazdırır, `filtrele` belirli bir tarihten itibaren olan siparişleri yeni bir liste olarak döndürür ve `ozet` toplam ciroyu, ortalama tutarı ve en büyük siparişi hesaplar. Kullanıcıdan veri alma işi `metin_al`, `tam_sayi_al`, `ondalik_al` ve `tarih_al` yardımcı fonksiyonlarına bırakılmıştır; bunlar geçerli bir değer gelene kadar tekrar sorar. Tüm bu fonksiyonlar `while` döngüsüyle çalışan bir `menu()` üzerinden kullanılır; menü geçersiz seçimleri reddeder ve Ctrl+C ile hata vermeden kapanır.

## 2. Kod

`kayit_defteri.py`:

```python
# Döküm atölyesi sipariş kayıt defteri
#
# Her sipariş bir sözlüktür. Alanlar:
#   musteri      (str)   : Müşteri adı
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
        "urun": "Pik döküm kasnak",
        "adet": 40,
        "birim_fiyat": 185.50,
        "tarih": "2026-11-24",
    },
    {
        "musteri": "Demir Otomotiv",
        "urun": "Alüminyum pompa gövdesi",
        "adet": 120,
        "birim_fiyat": 72.25,
        "tarih": "2026-11-28",
    },
]


def kayit_ekle(defter, musteri, urun, adet, birim_fiyat, tarih):
    # Gelen bilgilerle yeni bir sipariş sözlüğü oluştur
    yeni_kayit = {
        "musteri": musteri,          # Müşteri adı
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
                urun = metin_al("Ürün: ")         # Ürün adını al
                adet = tam_sayi_al("Adet: ")      # Adedi al
                birim_fiyat = ondalik_al("Birim fiyat (TL): ")          # Birim fiyatı al
                tarih = tarih_al("Tarih (YYYY-AA-GG, boş = bugün): ")   # Tarihi al
                kayit = kayit_ekle(siparisler, musteri, urun, adet, birim_fiyat, tarih)  # Deftere ekle
                print(f"Eklendi: {kayit['musteri']} | {kayit['urun']} | {kayit['adet']} adet | "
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
```

## 3. Ekran Görüntüleri

![Geçersiz menü seçimi](ekran_goruntuleri/01_gecersiz_secim.png)

Menüde olmayan "9" ve "a" seçimleri girildiğinde program "Geçersiz seçim" uyarısı verip menüyü tekrar gösteriyor.

![Sipariş ekleme](ekran_goruntuleri/02_siparis_ekleme.png)

Sipariş eklenirken geçersiz adet girişleri ("abc" ve 0) reddediliyor, virgüllü "48,75" fiyat kabul ediliyor ve "2026-1-5" tarihi 2026-01-05 olarak kaydedilip tutar 926.25 TL hesaplanıyor.

![Tarih filtresi](ekran_goruntuleri/03_filtre.png)

Tüm siparişlerden sonraki bir tarihle (2027-01-01) filtreleme yapıldığında program "Bu tarihten itibaren sipariş yok." mesajını gösteriyor.

![Listeleme ve özet](ekran_goruntuleri/04_listele_ozet.png)

Eklenen kayıtla birlikte siparişlerin listelenmesi ve toplam ciro, ortalama tutar ve en büyük siparişin özeti.

## 4. Tasarım Kararı Yazısı

Aynı uygulamayı YZ'ye bir de yalnızca listelerle yazdırıp iki sürüme telefon alanı ekledim.

Okunabilirlik: kayit["birim_fiyat"] neyi tuttuğunu kendisi söylüyor. kayit[3] ifadesini anlamak içinse alanların sırasını ezbere bilmek ya da dosyanın başındaki açıklamaya dönmek gerekiyor.

Hataya açıklık: Telefonu müşteriden sonra ekleyince listeli sürümde 9 satırın index'i birer kaydı. Bu satırlar tek tek eski hâline döndürülüp denendiğinde program 9 durumun yalnızca 2'sinde çöktü, 7'sinde hata vermeden yanlış çıktı üretti. En tehlikelisi birim fiyat satırıydı: adet, fiyat yerine "40.00 TL" olarak göründü; çıktı mantıklı durduğu için hata ancak tutarla karşılaştırılınca fark ediliyor. Sözlüklü sürümde bir satır unutulsa yalnızca yeni alan görünmez, diğer alanlar bozulmaz.

Geliştirilebilirlik: Telefon için sözlüklü sürümde mevcut satırlardan yalnızca 3'ü değişti, listeli sürümde 20'si. Sözlükte yeni alan çoğunlukla yeni satır yazmak demek, listede ise eski satırları düzeltmek.

Listeli sürümün de avantajı var: her kayıt tek satıra sığıyor; alan yapısı hiç değişmeyecekse bu yeterli. ADET = 2 gibi sabitlerle index sorunu büyük ölçüde azaltılabilir, ama bu sözlüğün zaten yaptığını elle taklit etmek olur.

Seçim: Bu yüzden sözlüklü sürümü seçtim; atölyede teslim tarihi gibi yeni alanlar eklemek muhtemel ve sessiz bir index hatası müşteriye yanlış fiyat verilmesine yol açabilir. Ayrıca sözlük JSON'a birebir benzediği için kayıtları dosyaya kaydetmek kolaylaşıyor.

## 5. Prompt Günlüğü

| İstemim | YZ ne yaptı? | Ben ne yaptım? |
|---|---|---|
| Sipariş alanlarını verip sözlük listesi olarak göstermesini istedim, fonksiyon yazmamasını söyledim | siparisler listesini 2 örnek kayıtla yazdı, tutarı saklamadı | Tipleri kontrol ettim (adet int, fiyat float), tutarı elle doğruladım (7420) |
| Bu tabloyu kurmasını ve input/print kullanmadan, parametre olarak gelen listeye kayıt ekleyip eklenen kaydı döndüren kayit_ekle fonksiyonunu test bloğuyla yazmasını istedim | Tablo başlığı dosyada zaten vardı, onu korudu ve altına iki satır ekledi. kayit_ekle fonksiyonunu satır satır yorumlarla yazdı ve test bloğunu çalıştırdı (kayıt sayısı 3 çıktı). Varsayım/eksik: Fonksiyon hiç doğrulama yapmıyor; adet int mi, fiyat float mı, tarih "YYYY-AA-GG" formatında mı diye bakmıyor, negatif veya sıfır adet de kabul ediliyor. Test bloğu global siparisler listesini kullanıyor; bu, fonksiyonun içinde değil ana blokta olduğu için kurala aykırı olmadığını varsaydı. Yorumların bir kısmı satır sonunda değil satırın üstünde. | Testi çalıştırdım (kayıt sayısı 3). Fonksiyonda input/print olmadığını, parametre olarak gelen listeyi kullandığını ve kaydı döndürdüğünü kontrol ettim. Doğrulamayı bilinçli olarak menüye bıraktım. |
| Tutarı döndüren tutar_hesapla ile siparişleri sıra numarası, 2 ondalıklı TL fiyat/tutar ve boş liste mesajıyla yazdıran listele fonksiyonlarını yazıp test bloğunu güncellemesini istedim | Önceki satırın 3. sütununa verilen metni aynen yazdı. tutar_hesapla (tek satır, print yok) ve listele fonksiyonlarını satır yorumlarıyla ekledi. Test bloğuna listele(siparisler) ve listele([]) çağrılarını ekledi, çalıştırdı ve çıktıyı doğruladı (7420.00 / 8670.00 / 1218.75 TL ve "Henüz kayıt yok."). Varsayım/eksik: Satır biçimini ("1. Müşteri \| Ürün \| 40 adet \| 185.50 TL \| tarih \| Tutar: ... TL") kendisi seçti. Sayılar Türkçe biçimde değil, nokta ondalık ayraçla ve binlik ayraç olmadan yazılıyor (7420.00, 7.420,00 değil). Uzun müşteri/ürün adlarında sütunlar hizalı durmuyor. tutar_hesapla eksik anahtar veya yanlış tipte veri gelirse hata veriyor, kontrol yok. Var olan kayit_ekle testini silmedi, listele çağrılarını onun arkasına ekledi; bu yüzden listede 3 kayıt görünüyor. | Tutarları elle hesapladığım değerlerle karşılaştırdım (7420 / 8670 / 1218,75 TL), boş liste mesajını test ettim. Aynı hesap iki yerde tekrar etmesin diye tutar_hesapla'nın ayrı fonksiyon olmasını istedim ve listele'nin onu çağırdığını kontrol ettim. |
| Print kullanmadan ve orijinal listeyi değiştirmeden verilen tarihe eşit veya sonraki siparişleri yeni liste olarak döndüren filtrele fonksiyonunu yazıp test bloğuna eklemesini istedim | Önceki satırın 3. sütununa verilen metni aynen yazdı. filtrele fonksiyonunu satır yorumlarıyla yazdı: tarihleri metin olarak >= ile karşılaştırıyor, çünkü "YYYY-AA-GG" biçiminde metin sırası tarih sırasıyla aynı. Testleri ekleyip çalıştırdı: "2026-11-28" için 2 kayıt, "2026-12-01" için 0 kayıt çıktı. İstenmediği hâlde orijinal listenin uzunluğunu (3) yazdıran bir test satırı da ekledi. Varsayım/eksik: Tarih biçimi kontrol edilmiyor; "2026-1-5" gibi sıfırsız bir tarih gelirse karşılaştırma sessizce yanlış sonuç verir. Yeni liste aynı sözlük nesnelerini içeriyor (sığ kopya); liste değişmiyor ama sonuçtaki bir kaydın alanı değiştirilirse orijinaldeki kayıt da değişir. listele filtrelenmiş sonucu 1'den numaralandırıyor, bu numaralar orijinal listedeki sıra numaraları değil. | 2026-11-28 filtresinde 2 kayıt geldiğini, sınırdaki tarihin dahil olduğunu ve 11-24'ün elendiğini kontrol ettim; 2026-12-01 için 0 sonuç ve orijinal listenin 3 kayıtla kaldığını doğruladım. Fonksiyonun ekrana yazmayıp yeni liste döndürmesini, gösterme işini listele'ye bırakmasını istedim. Tarih biçimi kontrolünü menüye bıraktım. |
| tutar_hesapla ve max(key=tutar_hesapla) kullanarak toplam ciro, ortalama tutar ve en büyük siparişi sözlük olarak döndüren, boş defterde None veren ozet fonksiyonunu yazıp test bloğuna eklemesini istedim | Önceki satırın 3. sütununa verilen metni aynen yazdı. ozet fonksiyonunu satır yorumlarıyla yazdı: boş defter kontrolünü en başa koydu, toplamı döngüyle tutar_hesapla üzerinden topladı, ortalamayı toplam / kayıt sayısı ile ve en büyük siparişi max(defter, key=tutar_hesapla) ile buldu. Testleri çalıştırdı: toplam 17308.75 TL, ortalama 5769.58 TL, en büyük sipariş Demir Otomotiv (8670.00 TL), boş defterde None. Varsayım/eksik: Her kaydın tutarı iki kez hesaplanıyor (bir kez toplamda, bir kez max'ta); küçük defterde sorun değil ama tekrar var. İki siparişin tutarı eşitse max ilk geleni seçer, bu belirtilmedi. Değerler sözlükte yuvarlanmadan float olarak duruyor, 2 ondalığa yuvarlama sadece yazdırırken yapılıyor. ozet None döndürebildiği için onu kullanan kodun (ileride menü) önce None kontrolü yapması gerekiyor, yoksa sonuc["toplam_ciro"] hata verir. Test bloğunda iki satıra bölünen print'in yalnızca ikinci satırında yorum var. | Toplam (17308,75), ortalama (5769,58) ve en büyük siparişi (Demir Otomotiv) elle hesapladığım değerlerle karşılaştırdım, boş defterde None döndüğünü test ettim. Sıfıra bölme ve boş listede max hatası olmasın diye boş defterde None dönmesini şart koştum. |
| Test bloğunu test_kayit_defteri.py'ye taşımasını, geçerli değer gelene kadar soran ve çökmeyen girdi fonksiyonlarını (metin_al, tam_sayi_al, ondalik_al, tarih_al) ve Ctrl+C'ye dayanıklı while döngülü menu() fonksiyonunu yazmasını istedim | Önceki satırın 3. sütununa verilen metni aynen yazdı. Test bloğunu test_kayit_defteri.py'ye taşıdı; fonksiyonları ve siparisler listesini kayit_defteri'nden import ediyor ve çıktılar öncekiyle aynı. Dört girdi fonksiyonunu ve menu()'yü satır yorumlarıyla yazdı. Menüyü hazır girdilerle (pipe) çalıştırıp şunları denedi: 9, harf ve boş seçim; boş müşteri adı; "abc", 0 ve -3 adet; "xyz", 0, -5 ve "nan" fiyat; "48,75" fiyat; 2026-13-01 ve 2026-02-30 tarihleri; "2026-1-5" tarihinin 2026-01-05 olarak kaydedilmesi; boş tarihin bugün olması; boş filtre mesajı; özet; 0 ile çıkış; Ctrl+C (SIGINT ile taklit edildi) ve Ctrl+D. Hepsi beklendiği gibi çalıştı. İstenmeden eklenenler: ondalik_al'a math.isfinite kontrolü ekledi ve gerekçe olarak 'nan'ın 0'dan büyük kontrolünü geçtiğini yazdı; bu yanlıştı, kontrolü geçen yalnızca 'inf'. Ctrl+D (EOFError) de Ctrl+C gibi yakalanıyor. 0 seçilince de "Çıkış yapıldı." yazılıyor. Varsayım/eksik: Veriler dosyaya kaydedilmiyor; program kapanınca eklenen siparişler kayboluyor ve her açılışta 2 örnek kayıtla başlanıyor. menu() parametre almadığı için global siparisler listesini kullanıyor (diğer fonksiyonlara parametre olarak veriyor). Kayıt girerken Ctrl+C'ye basılırsa sadece o kayıt iptal edilmiyor, programın tamamı kapanıyor. Binlik ayraçlı fiyat ("1.234,56") ve "25.0" gibi ondalıklı adet reddediliyor. Gelecek tarihler kabul ediliyor, adet ve fiyat için üst sınır yok. Test dosyası assert kullanmıyor, sadece yazdırıyor; sonuçları gözle kontrol etmek gerekiyor. Menü gerçek bir terminalde elle değil, hazır girdilerle denendi. İki satıra bölünen print'lerde yorum yalnızca son satırda var. | Menüyü elle test ettim: 9 ve 'a' girişleri 'Geçersiz seçim' verdi; adet için 'abc' ve 0 reddedildi, '48,75' virgüllü fiyat kabul edildi; '2026-1-5' girişinin 2026-01-05 olarak kaydedildiğini ve tutarın doğru olduğunu (19 × 48,75 = 926,25) kontrol ettim; 2026-13-01 gibi geçersiz tarih ve boş müşteri adı reddedildi; filtre ve özet mesajları doğru çıktı; test_kayit_defteri.py ayrı çalıştı. Sıfırsız tarihin yeniden biçimlendirilmesini, None kontrolünü ve Ctrl+C ile temiz çıkışı ben şart koştum. YZ'nin 'nan 0'dan büyük kontrolünü geçiyor' iddiasını Python'da denedim: float('nan') > 0 False, float('inf') > 0 True döndü; isfinite kontrolü asıl olarak inf için gerekli, gerekçeyi düzelttim. |
| Aynı uygulamayı sadece listelerle (index ile erişim, sabit yok) kayit_defteri_liste.py'de yazmasını, iki dosyanın karsilastirma/ klasöründeki kopyalarına musteri'den sonra gelen telefon alanını eklemesini, diff ile değişiklikleri raporlamasını ve yeni alan eklemenin hangi satırları etkilediğini açıklamasını istedim | Önceki satırın 3. sütununa verilen metni aynen yazdı. kayit_defteri_liste.py'yi yazdı ve iki sürümü aynı hazır girdilerle çalıştırdı; çıktılar birebir aynı çıktı. Sözlük yasak olduğu için ozet de liste döndürüyor ([toplam, ortalama, en_buyuk]); bu kendi kararıydı. Dosyanın başına hangi index'in hangi alan olduğunu anlatan bir yorum ekledi. Kopyaları oluşturup telefonu, her değişikliğin dosyada tam bir kez eşleştiğini kontrol eden bir betikle ekledi; iki kopya da aynı çıktıyı verdi. Asıl dosyalara dokunulmadığını kontrol etti. diff sonucu: sözlüklü sürümde 3 satır değişti, 6 satır eklendi; listeli sürümde 20 satır değişti, 3 satır eklendi. Unutma testi: index'i kayan 9 satırın her birini tek tek eski hâline döndürüp çalıştırdı. 2'si hata verdi (tutar_hesapla, filtrele), 7'si hata vermeden yanlış çıktı üretti. En tehlikelisi listele'deki birim fiyat satırı: adedi fiyat gibi gösteriyor ("40.00 TL"), sayı makul göründüğü için fark edilmesi zor. Varsayım/eksik: Listeli sürüm için ayrı bir test dosyası yazmadı, doğrulamayı sözlüklü sürümle aynı çıktıyı vermesine dayandırdı. test_kayit_defteri.py kopyalanmadı; telefonlu kopyalarda kayit_ekle'nin imzası değiştiği için o test dosyası kopyalarla çalışmaz. Örnek telefon numaraları uydurma. Telefon için biçim kontrolü yok, metin_al ile alınıyor. Unutma testi sadece tek bir satırın unutulduğu durumları denedi; birden fazla satırın birlikte unutulduğu durumlar denenmedi. | Listeli sürümün sözlüklü sürümle aynı çıktıyı verdiğini kontrol ettim. Telefonu bilinçli olarak musteri'den sonra ekletip index kaymasını ölçtürdüm; listele'deki birim fiyat satırını kendim eski index'e döndürüp adetin '40.00 TL' fiyat gibi göründüğünü gördüm, sonra geri aldım. Tasarım yazısını bu bulgulara dayanarak kendim yazdım. |

## 6. YZ Kullanım Beyan Formu

| Alan | Bilgi |
|---|---|
| Kullanılan YZ araçları | Claude (claude.ai) – süreç planlama, istemlerin hazırlanması ve çıktıların kontrolü; Claude Code (VS Code) – kodun yazılması, testler ve listeli karşılaştırma sürümü |
| Kullanma amacı | Fonksiyonların adım adım yazdırılması, girdi kontrollerinin eklenmesi, sözlük ve liste tasarımlarının karşılaştırılması için deney yapılması |
| Kontrol ve sorumluluk | Yapay zekâ tarafından üretilen içeriği gözden geçirdiğimi, gerekli düzeltmeleri yaptığımı ve teslim ettiğim çalışmanın doğruluğundan ve akademik dürüstlüğünden sorumlu olduğumu beyan ederim. |
| Öğrencinin adı-soyadı | Fatih Mehmet Ata |
| Tarih ve İmza | 30.11.2026 – Fatih Mehmet ATA (elektronik ortamda beyan edilmiştir) |

## 7. Kaynak

Anthropic. (2026). *Claude* [Büyük dil modeli]. https://claude.ai

## 8. GitHub Deposu

https://github.com/34-ata/gep1316-odev4
