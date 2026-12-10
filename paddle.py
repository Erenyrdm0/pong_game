"""Paddle (raket) sınıfı: oyuncunun kontrol ettiği dikey çubuk."""

from turtle import Turtle
import config


# "class Paddle(Turtle)" -> Paddle, Turtle'dan miras alır (kalıtım).
# Yani Paddle, Turtle'ın tüm özelliklerine (goto, xcor, ycor, color...) sahip olur,
# biz sadece rakete özel davranışları (move_up, move_down) ekleriz.
class Paddle(Turtle):

    # __init__ = yapıcı metot. "Paddle(-350)" yazıldığında otomatik çalışır.
    # self = oluşturulan raketin kendisi. x_position = raketin yatay konumu.
    def __init__(self, x_position):
        super().__init__()                     # Önce üst sınıfın (Turtle) kurulumunu çalıştır
        self.shape("square")                   # Raketin şekli kare olsun
        self.color(config.FG_COLOR)            # Rengini ayarla (beyaz)
        self.shapesize(stretch_wid=config.PADDLE_STRETCH_LEN,   # Dikeyde 5 kat uzat -> 100px boy
                       stretch_len=config.PADDLE_STRETCH_WID)   # Yatayda 1 kat bırak -> 20px en
        self.penup()                           # Kalemi kaldır: hareket ederken arkasında çizgi bırakmasın
        self.speed(0)                          # Animasyon hızı 0 = en hızlı (anında yer değiştirir)
        self.goto(x_position, 0)               # Raketi başlangıç konumuna götür (dikeyde ortada)

    def _max_y(self):
        """Raketin merkezinin çıkabileceği en yüksek y değerini hesaplar.

        Başındaki "_" işareti: bu metot sınıfın içinde kullanılmak için yazıldı,
        dışarıdan (main.py'den) çağrılması beklenmiyor demektir.
        """
        half_height = config.PADDLE_STRETCH_LEN * 20 / 2   # Raketin yarı boyu: 5 * 20 / 2 = 50 piksel
        # Turtle bir nesnenin konumunu MERKEZİNE göre tutar. Raketin üst kenarı
        # ekranın üst kenarına (y = 300) değdiğinde merkezi 300 - 50 = 250'de olur.
        return config.SCREEN_HEIGHT / 2 - half_height       # 600 / 2 - 50 = 250

    def move_up(self):
        """Raketi yukarı taşı; ekranın üstünden dışarı çıkmasına izin verme."""
        new_y = self.ycor() + config.PADDLE_SPEED           # Şu anki y'ye adım miktarını ekle (yukarı = y artar)
        # min(a, b) küçük olanı döndürür. new_y sınırı aşarsa (ör. 260), sınır (250) seçilir.
        # Böylece raket tam kenara yapışır, dışarı taşmaz.
        new_y = min(new_y, self._max_y())
        self.goto(self.xcor(), new_y)                        # x aynı kalır, sadece y değişir

    def move_down(self):
        """Raketi aşağı taşı; ekranın altından dışarı çıkmasına izin verme."""
        new_y = self.ycor() - config.PADDLE_SPEED           # Adım miktarını çıkar (aşağı = y azalır)
        # max(a, b) büyük olanı döndürür. Alt sınır üst sınırın eksilisidir (-250).
        # new_y -260 olursa -250 seçilir.
        new_y = max(new_y, -self._max_y())
        self.goto(self.xcor(), new_y)                        # x aynı kalır, sadece y değişir

    def reset_position(self):
        """Yeni sayıdan sonra raketi ortaya al."""
        self.goto(self.xcor(), 0)              # x aynı kalsın (sol/sağ tarafında), y'yi 0'a (ortaya) çek
