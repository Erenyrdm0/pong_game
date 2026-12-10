"""Paddle (raket) sınıfı: oyuncunun kontrol ettiği dikey çubuk."""

# turtle kütüphanesinden Turtle sınıfını alıyoruz.
# Turtle = ekranda çizilebilen ve hareket ettirilebilen bir nesne.
from turtle import Turtle

# Kendi ayar dosyamız; config.PADDLE_SPEED gibi değerlere buradan ulaşırız.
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

    def move_up(self):
        """Raketi yukarı taşı.

        TODO: Yeni y = ycor() + PADDLE_SPEED.
              Raketin üst kenarı ekranın dışına çıkmasın (sınır kontrolü).
        """
        pass                                   # "pass" = hiçbir şey yapma. Kodu yazınca bunu sil.

    def move_down(self):
        """Raketi aşağı taşı. TODO: move_up'ın tersi + alt sınır kontrolü."""
        pass                                   # Şimdilik boş; kendi kodunla değiştir

    def reset_position(self):
        """Yeni sayıdan sonra raketi ortaya al."""
        self.goto(self.xcor(), 0)              # x aynı kalsın (sol/sağ tarafında), y'yi 0'a (ortaya) çek
