"""Ball (top) sınıfı: hareket ve sekme mantığı."""

import random               # Rastgele seçim yapmak için Python'un hazır kütüphanesi
from turtle import Turtle
import config              # Hız gibi ayarları config.py'den okuyacağız


# Ball, Turtle'dan miras alır; böylece goto, xcor, ycor gibi metotları hazır gelir.
class Ball(Turtle):

    # Ball() yazıldığında çalışan yapıcı metot
    def __init__(self):
        super().__init__()                      # Turtle'ın kendi kurulumunu çalıştır
        self.shape("circle")                    # Top yuvarlak olsun
        self.color(config.FG_COLOR)             # Rengi beyaz
        self.penup()
        self.speed(0)                           # Animasyonsuz, anında hareket
        # Top her karede x ve y yönünde ne kadar ilerleyecek?
        # dx pozitifse sağa, negatifse sola gider.
        # dy pozitifse yukarı, negatifse aşağı gider.
        self.dx = config.BALL_START_SPEED       # Yatay hız (başlangıçta sağa doğru)
        self.dy = config.BALL_START_SPEED * random.choice([1, -1])  # Dikey hız (yukarı ya da aşağı, rastgele)

    def move(self):
        """Topu bir adım ilerletir. Oyun döngüsü bunu her karede (saniyede ~60 kez) çağırır."""
        new_x = self.xcor() + self.dx           # Şu anki x konumuna yatay hızı ekle
        new_y = self.ycor() + self.dy           # Şu anki y konumuna dikey hızı ekle
        self.goto(new_x, new_y)                 # Topu yeni konumuna taşı

    def bounce_y(self):
        """Üst veya alt duvara çarpınca topu dikeyde geri sektirir."""
        # dy'yi -1 ile çarpmak işaretini ters çevirir:
        #   dy = 3  (yukarı gidiyor)  ->  dy = -3 (artık aşağı gidiyor)
        #   dy = -3 (aşağı gidiyor)   ->  dy = 3  (artık yukarı gidiyor)
        # dx'e dokunmuyoruz; top yatayda aynı yöne gitmeye devam eder.
        self.dy *= -1                           # "a *= b" kısaltması "a = a * b" demektir

    def bounce_x(self):
        """Rakete çarpınca topu yatayda geri sektirir ve biraz hızlandırır."""
        self.dx *= -1                           # Yatay yönü ters çevir: sağa giden top sola döner (veya tersi)
        # Her raket vuruşunda oyun biraz zorlaşsın diye iki hızı da çarpanla büyütüyoruz.
        # BALL_SPEED_UP = 1.1 ise hız %10 artar: 3 -> 3.3 -> 3.63 -> ...
        self.dx *= config.BALL_SPEED_UP         # Yatay hızı artır
        self.dy *= config.BALL_SPEED_UP         # Dikey hızı artır (yönü değişmez, sadece büyür)

    def reset_position(self, direction):
        """Sayıdan sonra topu ortaya alır ve başlangıç hızıyla yeniden servis eder.

        direction: 1 ise top sağa, -1 ise sola doğru başlar (sayıyı yiyen tarafa servis).
        """
        # Not: Bu metodun adı "reset" değil çünkü Turtle'ın kendi reset() metodu var;
        # aynı ismi kullanırsak onu ezer ve beklenmedik hatalar çıkabilir.
        self.goto(0, 0)                                 # Topu ekranın tam ortasına ışınla
        # Yatay hız = başlangıç hızı * yön.
        #   direction = 1  ->  dx = 3   (sağa gider)
        #   direction = -1 ->  dx = -3  (sola gider)
        # Böylece rakete çarpmalarla artan hız da sıfırlanmış olur.
        self.dx = config.BALL_START_SPEED * direction
        # Dikey yön her serviste rastgele seçilir; top bazen yukarı, bazen aşağı gider.
        # random.choice([1, -1]) listeden rastgele bir eleman seçer: ya 1 ya -1.
        self.dy = config.BALL_START_SPEED * random.choice([1, -1])
