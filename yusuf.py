#import json
import json

#kitaplar = [{
    #"ad": "Yusuf backend'e baslama seruveni",
    #"yazar": "Yusuf",
    #"sayfa": 120
#},
#{
     #"ad": "murat",
        #"yazar": "anan",
        #"sayfa": 190
#}

#]

#with open("kitaplar.json", "w", encoding="utf-8") as dosya:
    #json.dump(kitaplar, dosya, ensure_ascii=False, indent=4)

# open("kitaplar.json", "r", encoding="utf-8") as dosya:
    #veri = json.load(dosya)

#print(veri)
#print(type(veri))
#import json

#ogrenciler = [
    #{
        #"isim": "Ali",
        #"yas": 20,
        #"bolum": "Bilgisayar"
    #},
    #{
        #"isim": "Ayse",
        #"yas": 22,
        #"bolum": "Tip"
    #}
#]

#with open("ogrenciler.json", "w", encoding="utf-8") as dosya:
    #json.dump(ogrenciler, dosya, ensure_ascii=False, indent=4)

#with open("ogrenciler.json", "r", encoding="utf-8") as dosya:
    #veri = json.load(dosya)

#print(veri)
#print(type(veri))
#import json

#jujutsukaisen =[
    #{
        #"ad": "gojo satoru",
        #"yaş": 28,
        #"seviye": "özel seviye"
    #},
    #{
        #"ad": "okkotsu yuta",
        #"yaş": 18,
        #"seviye": "özel seviye"
    #},
    #{
        #"ad": "itadori yuji",
        #"yaş": 16,
        #"seviye": "1.sınıf"
    #},
    #{
        #"ad": "maki zenin",
        #"yaş": 16,
        #"seviye": "4.sınıf"
    #}
#]
#with open("yusuf.json", "w", encoding="utf-8") as dosya:
    #json.dump(jujutsukaisen, dosya, ensure_ascii=False, indent=4)

#with open("yusuf.json", "r", encoding="utf-8") as dosya:
    #veri = json.load(dosya)
#print(veri[0]["ad"])
#print(veri[1]["yaş"])
#print(veri[3]["seviye"])
#print(type(veri))
#with open("gunluk.txt", "w", encoding="utf-8") as dosya:
    #dosya.write("- Bugün dosya işlemlerini öğrendim.\n- Dosya işlemlerini tekrar ettim")

#with open("gunluk.txt", "a", encoding="utf-8") as dosya:
    #dosya.write("\n- Append konusunu da öğrendim")

#with open("gunluk.txt", "r", encoding="utf-8") as dosya:
    #veri = dosya.read()
#print(veri)
#print(type(veri))
# JSON nedir
# json.dump() ile dosyaya veri yazma
# json.load() ile dosyadan veri okuma
# list ve dict yapısı
# type() ile veri türünü öğrenme

# Dosya işlemleri
# with open() kullanımı
# "w" ile dosyaya yazma
# "r" ile dosya okuma
# "a" ile dosyanın sonuna ekleme
# write() ile yazı yazma
# read() ile dosyanın içini okuma
# \n ile alt satıra geçme

# Python'da girinti kuralları
# with yapısında girinti kullanı
#with open("anime.txt", "w", encoding="utf-8" ) as dosya:
    #dosya.write("- En sevdiğim anime jujutsu kaisen.\n- 2. En sevdiğim anime my dress up darling")

#with open("anime.txt", "a", encoding="utf-8") as dosya:
    #dosya.write("\n- en seviğim 2 animeyide yazdım")

#with open("anime.txt", "r", encoding="utf-8") as dosya:
        #veri = dosya.read()
#print(veri)
#print(type(veri))
# "w" ile dosyaya ilk veriyi yazdım.
# "a" ile dosyanın sonuna yeni satır ekledim.
# "r" ile dosyayı okuyup ekrana yazdırdım.
# read() sonucu string olduğu için type(veri) -> str olur
#"--------------------------------------------------------------"
#class Araba:
    #def __init__(self, marka, model):
        #self.marka = marka
        #self.model = model

#Araba1 = Araba("BMW", "M5")
#Araba2 = Araba("MERCEDES", "G63")

#print(Araba1.marka, Araba1.model)
#print(Araba2.marka, Araba2.model)
#class Araba:
    #def __init__(self, marka, model):
        #self.marka = marka
        #self.model = model

    #def bilgi_ver(self):
        #print(f"Arabanin markasi {self.marka}, modeli {self.model}")

#araba1 = Araba("BMW", "M5")
#araba2 = Araba("Mercedes", "G63")

#araba1.bilgi_ver()
#araba2.bilgi_ver()
#class Oyuncu:
    #def __init__(self, isim, seviye):
        #self.isim = isim
        #self.seviye = seviye
    #def tanit(self):
        #print(f"Oyuncunun adı {self.isim}, seviyesi {self.seviye}")

#oyuncu1 =Oyuncu("yusuf"," 10000000")
#oyuncu2 =Oyuncu("furkan"," 0.001")

#oyuncu1.tanit()
#oyuncu2.tanit()
#---------------------------------------------------------------------------------
#import json

#film = {
    #"ad": "Gojo Satoru",
    #"yonetmen": "Mehmet",
    #"yil": 2026
#}

#with open("film.json", "w", encoding="utf-8") as dosya:
    #json.dump(film, dosya, ensure_ascii=False, indent=4)

#with open("film.json", "r", encoding="utf-8") as dosya:
    #veri = json.load(dosya)

#print(veri)
#print(type(veri))
#with open("not.txt", "w", encoding="utf-8") as dosya:
    #dosya.write("yazımı yazdım")

#with open("not.txt", "r", encoding="utf-8") as dosya:
    #veri = dosya.read()

#print(veri)
#print(type(veri))


#import json

#oyun= {
    #"ad":"yusuf",
    #"tur":"aksiyon"
      #}
#with open('yusuf.json','w',encoding='utf-8') as dosya:
    #json.dump(oyun,dosya,ensure_ascii=False,indent=4)

#with open('yusuf.json','r',encoding='utf-8') as dosya:
    #veri = json.load(dosya)

#print(veri)
#print(type(veri))
#class Telefon:
    #def __init__(self, marka, model):
        #self.marka = marka
        #self.model = model

#telefon1 = Telefon("Samsung", "S24")

#(telefon1.marka)
#print(telefon1.model)
#class Telefon:
    #def __init__(self, marka, model):
        #self.marka = marka
        #self.model = model

#telefon1 = Telefon("apple", "16 pro")
#telefon2 = Telefon("samsung", "s25ultra")

#print(telefon1.marka)
#print(telefon1.model)
#print(telefon2.marka)
#print(telefon2.model)
#-----------------------------------------------------------------
#import json
#oyun = {
    #"ad": "god of war",
    #"tur": "aksiyon"
#}

#with open("oyun.json", "w", encoding="utf-8") as dosya:
    #json.dump(oyun, dosya, ensure_ascii=False, indent=4)

#with open("oyun.json", "r", encoding="utf-8") as dosya:
    #veri = json.load(dosya)
#print(veri)
#print(type(veri))
#class Dizi:
    #def __init__(self, ad, sezon):
        #self.ad = ad
        #self.sezon = sezon

    #def bilgi_ver(self):
        #print(f"Dizinin adi {self.ad}, sezon {self.sezon}")

#dizi1 = Dizi("Inception", 4)
#dizi1.bilgi_ver()
#import requests
#print(requests.__version__)
#from fastapi import FastAPI

#app = FastAPI()

#@app.get("/")
#def ana_sayfa():
    #return {"mesaj": "Merhaba"}
#def selam_ver(isim):
    #print(f"Merhaba {isim}")
#selam_ver("yusuf")
#def carp(a,b):
    #return a*b
#sonuc = carp(4,8)
#print(sonuc)
#def sehir_yaz(sehir):
    #return f"senin şehrin, {sehir}"
#cevap = sehir_yaz("karabük")
#print(cevap)
#def meslek_yaz(meslek):
    #return f"benim mesleğim {meslek}"
#cevap = meslek_yaz("yazılımcı")
#print(cevap)
#def tanit(isim,yas):
    #return f"benim adim {isim}, yasim {yas}"
#sonuc = tanit("yusuf",17)
#print(sonuc)
#def kayit(isim,yas,meslek):
    #if yas >18:
        #return f"{isim} yetişkin, mesleği {yas},{meslek}"
#else:
        #return f" veletsin sus {yas}"
#onay =kayit("yusuf",19,"yazılımcı babası")
#print(onay)
#def tanit(isim,yas,meslek):

    #if yas <13:
        #durum = "çocuk"
#elif yas <18:
        #durum = "genç"
#else:
        #durum = "yetişkin"
    #return f"adım {isim} yaşım {yas} mesleğim {meslek}, durumum {durum}"

#sonuc = tanit("yusuf",17,"yazlımcı")
#print(sonuc)
#import json
#veri =[]
#def ekle(isim,yas,meslek):
    #kisi ={
        #"isim":isim,
        #"yas":yas,
        #"meslek":meslek
    #}
    #veri.append(kisi)
#def kaydet():
    #with open("yusuf.json","w",encoding="utf-8") as dosya:
        #json.dump(veri,dosya,ensure_ascii=False,indent=4)
#ekle("yusuf",19,"yazlımcı")
#ekle("furkan",10,"terzi")
#ekle("burak",11,"yarrakçı")
#kaydet()
#print(veri)
#print(type(veri))
#import json
#veri = []
#def kitap_ekle(ad,yazar):
    #yazarlar = {
        #"ad":ad,
        #"yazar":yazar
    #}
    #veri.append(yazarlar) = append ile veri listeme yazarlarımı eklicem
    #return yazarlar
#def kitap_kaydet():
    #with open(r'yusuf.json','w',encoding='utf-8') as dosya:
        #json.dump(veri,dosya,ensure_ascii=False,indent=4)
#sonuc1 = kitap_ekle("yusuf","bilinmiyor")
#sonuc2 = kitap_ekle("yusuf","nasreddin hoca")
#kitap_kaydet()
#print(veri)
#print(type(veri))
#def kisi(isim,yas):
    #return f"{isim} yaş, {yas}"
#def yas_kontrol(yas):
    #if yas >=18:
        #cevap = "reşitsin"
#else:
        #cevap = "reşit değilsin"
    #return cevap
#sonuc = kisi("yusuf",17)
#sonuc2 = yas_kontrol(17)

#print(sonuc)
#print(sonuc2)
#def sicaklik_kontrol(derece):
    #if derece >= 30:
        #return "Hava cok sicak"
#else:
        #return "Hava normal"

#sonuc = sicaklik_kontrol(30)
#sonuc2 = sicaklik_kontrol(29)

#print(sonuc)
#print(sonuc2)
# sayi_kontrol(sayi):
    #if sayi > 0:
        #return "pozitif"
#else:
        #return "negatif"
#sonuc = sayi_kontrol(5)
#sonuc2 =sayi_kontrol(-2)
#print(sonuc)
#print(sonuc2)
#def karsilaştir(sayi1,sayi2):
    #if sayi1 > sayi2:
        #return "birinci sayi daha büyük"
#else:
        #return "ikinci sayı daha büyük"
#sonuc = karsilaştir(10,5)
#sonuc2 = karsilaştir(2,8)
#print(sonuc)
#print(sonuc2)
#def kullanici_kontrol(isim,sifre):
# if isim == "yusuf" and sifre == "1234":
# return "giriş başarılı"
    #else:
# return "giriş başarısız"
#sonuc = kullanici_kontrol("yusuf","1234")
#sonuc2 = kullanici_kontrol("ahmet","1567")
#print(sonuc)
#print(sonuc2)
#import json
#veri = []
#def ekle (isim,yas,meslek):
    #kisi = {
        #"isim": isim,
        #"yas": yas,
        #"meslek": meslek
    #}
    #veri.append(kisi)
#def kaydet():
    #with open('veri.json', 'w', encoding='utf-8') as json_file:
        #json.dump(veri, json_file, ensure_ascii=False, indent=4)

#def listele():
    #for kisı in veri:
        #print(kisı)
#ekle("yusuf",19,"yazlımcı")
#ekle("ahmet",10,"doktor")
#listele()
#kaydet()
#import json
#veri = []
#def film_ekle(filmadi,yonetmen,yil):
    #film = {
        #"filmadi": filmadi,
        #"yonetmen": yonetmen,
        #"yil": yil
    #}
    #veri.append(film)
#def kaydet():
    #with open('film.json','w',encoding='utf-8') as dosya:
        #json.dump(veri,dosya,ensure_ascii=False,indent=4)
#def listele():
    #for film in veri:
        #print(film)
#def film_sil(isim):
    #yeni_liste = []
    #for film in veri:
        #if film["filmadi"]!= isim:
            #yeni_liste.append(film)
    #veri.clear()
    #veri.extend(yeni_liste)


#film_ekle("inception","nolan",2010)
#film_ekle("Interstellar","nolan",2014)


#film_sil("inception")
#listele()
#kaydet()
#import json

#filmler = []

#while True:
    #film_adi = input("Film adi: ")
    #yonetmen = input("Yonetmen: ")
    #yil = input("Yil: ")

    #film = {
        #"filmadi": film_adi,
        #"yonetmen": yonetmen,
        #"yil": yil
    #}

    #filmler.append(film)

    #devam = input("Bir film daha eklemek istiyor musun? (e/h): ")

    #if devam == "h":
        #break

#with open("film.json", "w", encoding="utf-8") as dosya:
    #json.dump(filmler, dosya, ensure_ascii=False, indent=4)

#with open("film.json", "r", encoding="utf-8") as dosya:
    #okunan_veri = json.load(dosya)
#print(okunan_veri)
#veri = []

#marka = input("marka: ")
#model = input("model: ")
#fiyat = input("fiyat: ")



#telefon = {
    #"marka": marka,
    #"model": model,
    #"fiyat": fiyat
#}


#veri.append(telefon)

#print(veri)
#veri = []

#while True:
    #marka = input("Marka: ")
    #model = input("Model: ")
    #fiyat = input("Fiyat: ")

    #telefon = {
        #"marka": marka,
        #"model": model,
        #"fiyat": fiyat
    #}

    #veri.append(telefon)

    #cevap = input("Bir telefon daha eklemek istiyor musun? (e/h): ")

    #if cevap == "h":
        #break

#print(veri)
#sehirler = []
#sehirler.append("istanbul")
#sehirler.append("karabük")
#sehirler.append("şanlıurfa")
#for sehir in sehirler:
    #print(f"Meyve: {sehir}")
#meyveler = []
#meyveler.append("armut")
#meyveler.append("muz")
#meyveler.append("çilek")
#meyveler.append("portakal")
#for meyve in meyveler:
    #print(f"Meyve: {meyve} listeye eklendi")
#ogrenciler = []
#ogrenciler.append("yusuf")
#ogrenciler.append("furkan")
#ogrenciler.append("elber efe")

#for sira, ogrenci in enumerate(ogrenciler, start=1):
    #print(f"{sira}. {ogrenci} katıldı")
#anime = []
#anime.append("jujutsu kaisen")
#anime.append("my dress up darling")
#anime.append("hell paradise")
#anime.append("chainsaw man")

#for sira, fav in enumerate(anime, start=1):
    #print(f"{sira}. {fav}")
#kitaplar = []
#kitaplar.append("suç ve ceza")
#kitaplar.append("simyacı")
#.append("kürk mantolu madonna")

#for sira, kitap in enumerate(kitaplar,start=1):
    #print(f"{sira}. {kitap}")
#sayilar = []
#sayilar.append(10)
#sayilar.append(25)
#sayilar.append(7)
#sayilar.append(40)
#sayilar.append(30)
#for i in sayilar:
    #if i > 20:
#print(i)
#yaslar = []
#yaslar.append(15)
#yaslar.append(19)
#yaslar.append(27)
#yaslar.append(13)
#yaslar.append(32)
#for yas in yaslar:
    #if yas >= 18:
        #print(yas)
#notlar = []
#notlar.append(45)
#notlar.append(16)
#notlar.append(69)
#notlar.append(90)
#notlar.append(98)
#for x in notlar:
    #if x >= 50:
        #print(f"geçti:{x}")
#else:
        #print(f"kaldı:{x}")
#yaslar = []
#yaslar.append(15)
#yaslar.append(9)
#yaslar.append(26)
#yetiskinler = []
#cocuklar = []



#for yas in yaslar:
    #if yas >= 18:
        #yetiskinler.append(yas)
#else:
        #cocuklar.append(yas)

#print("Yetiskinler:", yetiskinler)
#print("Cocuklar:", cocuklar)
urun_fiyatlari = []
urun_fiyatlari.append(67)
urun_fiyatlari.append(89)
urun_fiyatlari.append(108)
urun_fiyatlari.append(210)
urun_fiyatlari.append(45)

pahali_urunler = []
ucuz_urunler = []

for urun in urun_fiyatlari:
    if urun >= 100:
        pahali_urunler.append(urun)
    else:
        ucuz_urunler.append(urun)
print(f"ucuz ürünler: {ucuz_urunler}")
print(f"pahali_urunler: {pahali_urunler}")