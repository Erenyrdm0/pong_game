"""Scoreboard: skoru tutar ve ekrana yazar."""

from turtle import Turtle   # Yazı yazmak için de bir Turtle kullanırız (görünmez bir "kalem" gibi)

import config               # Renk, ekran boyutu ve kazanma skoru için

# Yazı tipi: (yazı tipi adı, boyut, stil). Turtle'ın write() metodu bu formatı ister.
FONT = ("Courier", 24, "normal")


# Scoreboard da bir Turtle; ama ekranda bir şekil olarak görünmez, sadece yazı yazar.
class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()              # Turtle'ın kurulumunu çalıştır
        self.hideturtle()               # Turtle'ın ok/şekil işaretini gizle; sadece yazısı görünsün
        self.penup()                    # Yer değiştirirken çizgi çizmesin
        self.color(config.FG_COLOR)     # Yazı rengi beyaz
        self.left_score = 0             # Sol oyuncunun skoru (başlangıçta 0)
        self.right_score = 0            # Sağ oyuncunun skoru (başlangıçta 0)
        self.update()                   # Skoru ilk kez ekrana yaz ("0   0")

    def update(self):
        """Ekrandaki yazıyı yenile: önce clear(), sonra üst ortaya write()."""
        self.clear()                                    # Bu Turtle'ın daha önce yazdığı her şeyi sil
        self.goto(0, config.SCREEN_HEIGHT / 2 - 50)     # Ekranın üst ortasına git (y = 300 - 50 = 250)
        self.write(f"{self.left_score}   {self.right_score}",  # f-string: {} içindeki değişkenler metne yerleşir
                   align="center",                      # Yazıyı bulunduğu noktaya göre ortala
                   font=FONT)                           # Yukarıda tanımladığımız yazı tipini kullan

    def left_point(self):
        """TODO: left_score += 1, sonra update()."""
        # "+= 1" demek "kendisine 1 ekle" demektir. Skoru artırdıktan sonra ekranı yenilemeyi unutma.
        pass

    def right_point(self):
        """TODO: right_score += 1, sonra update()."""
        pass

    def winner(self):
        """Kazanan varsa "Sol"/"Sağ" döndür, yoksa None.

        TODO: skorları config.WINNING_SCORE ile karşılaştır.
        """
        # None = "hiçbir şey" demek. main.py'de "if winner:" kontrolü None'ı False sayar,
        # yani kazanan yoksa oyun devam eder.
        return None

    def game_over(self, winner_name):
        """TODO: Ekranın ortasına "<kazanan> kazandı!" yaz."""
        # İpucu: goto(0, 0) ile ortaya git, sonra write(...) kullan.
        # Dikkat: clear() çağırırsan skor yazısı da silinir.
        pass
