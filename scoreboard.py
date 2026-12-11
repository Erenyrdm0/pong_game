"""Scoreboard: skoru tutar ve ekrana yazar."""

from turtle import Turtle
import config

# Yazı tipi: (yazı tipi adı, boyut, stil). Turtle'ın write() metodu bu formatı ister.
FONT = ("Courier", 24, "normal")


# Scoreboard da bir Turtle; ama ekranda bir şekil olarak görünmez, sadece yazı yazar.
class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()              # Turtle'ın kurulumunu çalıştır
        self.hideturtle()               # Turtle'ın ok/şekil işaretini gizle; sadece yazısı görünsün
        self.penup()
        self.color(config.FG_COLOR)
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
        """Sol oyuncuya 1 puan ekler ve ekrandaki skoru yeniler."""
        self.left_score += 1            # "+= 1" demek "kendisine 1 ekle" demektir: 2 -> 3
        self.update()                   # Sayı sadece değişkende değişti; ekranda görünmesi için yeniden yaz

    def right_point(self):
        """Sağ oyuncuya 1 puan ekler ve ekrandaki skoru yeniler."""
        self.right_score += 1           # Sağ oyuncunun skorunu 1 artır
        self.update()                   # Ekrandaki yazıyı yeni skorla güncelle

    def winner(self):
        """Kazanan varsa "Sol" ya da "Sağ" döndürür, yoksa None döndürür."""
        # >= kullanıyoruz (== değil): skor bir şekilde hedefi aşarsa da kazanan yakalansın.
        if self.left_score >= config.WINNING_SCORE:     # Sol oyuncu kazanma skoruna ulaştı mı?
            return "Sol"                                # Evet -> kazananın adını döndür
        if self.right_score >= config.WINNING_SCORE:    # Sağ oyuncu kazanma skoruna ulaştı mı?
            return "Sağ"
        # İkisi de ulaşmadıysa buraya gelinir.
        # None = "hiçbir şey" demek. main.py'deki "if winner:" kontrolü None'ı False sayar,
        # yani kazanan yoksa oyun devam eder.
        return None

    def reset_scores(self):
        """Yeni oyun için iki skoru da sıfırlar ve ekranı temizler.

        Not: Adı "reset" değil çünkü Turtle'ın kendi reset() metodu var; onu ezmek istemiyoruz.
        """
        self.left_score = 0
        self.right_score = 0
        self.update()                   # update() önce clear() yapar; "kazandı" yazısı da silinir

    def show_paused(self):
        """Ekranın ortasına duraklatma yazısını ekler (skor yerinde kalır)."""
        self.goto(0, 0)
        self.write(f"Duraklatıldı ({config.PAUSE_KEY.upper()}: devam)", align="center", font=FONT)

    def hide_paused(self):
        """Duraklatma yazısını siler. update() her şeyi silip sadece skoru yeniden yazar."""
        self.update()

    def game_over(self, winner_name):
        """Ekranın ortasına "<kazanan> kazandı!" yazar.

        winner_name: winner() metodunun döndürdüğü "Sol" ya da "Sağ".
        """
        # Burada clear() ÇAĞIRMIYORUZ; çağırırsak üstteki son skor da silinir.
        # Yeni yazı eskisinin üstüne değil, ekranın başka bir yerine (ortaya) yazılacak.
        self.goto(0, 0)                                 # Ekranın tam ortasına git
        self.write(f"{winner_name} oyuncu kazandı!",    # Örnek çıktı: "Sol oyuncu kazandı!"
                   align="center",                      # Yazıyı ortala
                   font=FONT)                           # Skorla aynı yazı tipini kullan
        # Bir alt satıra, nasıl yeniden başlanacağını yaz (y = -40: ortanın biraz altı)
        self.goto(0, -40)
        self.write(f"Yeniden başlamak için {config.RESTART_KEY.upper()} tuşuna bas",
                   align="center",
                   font=("Courier", 16, "normal"))      # Daha küçük yazı
