from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

@app.get("/")
def ana_sayfa():
    return {"mesaj": "Merhaba"}
@app.get("/hakkimda")
def hakkimda():
    return {"isim": "Yusuf", "hedef": "Backend ogrenmek"}
@app.post("/kayit")
def kayit():
    return {"mesaj": "Kayit olusturuldu"}
@app.get("/selam/{isim}")
def selam_ver(isim):
    return {"mesaj": f"Merhaba {isim}"}
@app.get("/top/{sayi1}/{sayi2}")
def top(sayi1: int, sayi2: int):
    toplam = sayi1 + sayi2
    return {"sonuc": top}
class Sayilar(BaseModel):
    sayi1: int
    sayi2: int

@app.post("/topla")
def topla(veri: Sayilar):
    toplam = veri.sayi1 + veri.sayi2
    return {"sonuc": toplam}
@app.post("/carp")
def carp(veri: Sayilar):
    carp = veri.sayi1 * veri.sayi2
    return {"sonuc": carp}
kullanicilar = []

class Kullanici(BaseModel):
    isim: str
    yas: int

@app.post("/kullanici-ekle")
def kullanici_ekle(veri: Kullanici):
    kullanicilar.append({
        "isim": veri.isim,
        "yas": veri.yas
    })
    return {"mesaj": "Kullanici eklendi", "kullanici": veri}

@app.get("/kullanicilar")
def kullanicilari_listele():
    return {"kullanicilar": kullanicilar}