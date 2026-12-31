import random

ASAMALAR = (
r"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
)

class GameStart:

    def __init__(self, can=5, kelimeler= None ):
        self.can = can
        self.baslangic_can = can
        self.kelimeler = kelimeler if kelimeler is not None else ["patates", "soğan", "çilek", "armut", "elma","nane","muz", "karpuz", "kavun", "domates"]
        self.kelime = random.choice(self.kelimeler)
        self.tahminler = set()


    def adam_ciz(self):
        yalnis = self.baslangic_can - self.can
        print(ASAMALAR[yalnis])



    def goster(self):
        for harf in self.kelime:
            if harf in self.tahminler:
                print(harf, end=" ")
            else:
                print("_", end=" ")
        print()

    def harfGoster(self):
            gelenHarf = input("Lütfen bir harf tahmin edin: ").lower()

            if len(gelenHarf) !=1 or not gelenHarf.isalpha():
                print("Lütfen sadece bir harf girin.")
                return        
            
            if gelenHarf in self.tahminler:
                print("Bu harfi zaten tahmin ettiniz. Lütfen başka bir harf deneyin.")
                return
           
            self.tahminler.add(gelenHarf)
            
            self.goster()
                    
            if gelenHarf not in self.kelime:
                self.can -= 1
                print(f"Yanlış tahmin! Kalan can: {self.can}")
                self.adam_ciz()
            else:
                print(f"Doğru tahmin! Can: {self.can}")
                self.adam_ciz()


    def oyna(self):
        print("------Adam Asmaca Oyununa Hoşgeldiniz!-------")
        print(f"Kelimemiz {len(self.kelime)} harften oluşuyor. Toplam canınız: {self.can}")
        self.goster()
        self.adam_ciz()
        
        while self.can > 0 and not set(self.kelime) <= self.tahminler:
            self.harfGoster()

        if self.can == 0:
            print(f"Maalesef kaybettiniz! Kelime: {self.kelime}")
        else:
            print(f"Tebrikler! Kelimeyi doğru tahmin ettiniz: {self.kelime}")

    

while True:
    oyun = GameStart()
    oyun.oyna()

    cevap = input("Tekrar oynamak ister misiniz? (e/h): ").strip().lower()
    if cevap != "e":
        print("Görüşürüz!")
        break


