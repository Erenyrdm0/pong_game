"""Ball (top) sınıfı: hareket ve sekme mantığı."""

from turtle import Turtle   # Top da ekranda hareket eden bir Turtle nesnesidir

import config               # Hız gibi ayarları config.py'den okuyacağız


# Ball, Turtle'dan miras alır; böylece goto, xcor, ycor gibi metotları hazır gelir.
class Ball(Turtle):

    # Ball() yazıldığında çalışan yapıcı metot
    def __init__(self):
        super().__init__()                      # Turtle'ın kendi kurulumunu çalıştır
        self.shape("circle")                    # Top yuvarlak olsun
        self.color(config.FG_COLOR)             # Rengi beyaz
        self.penup()                            # Hareket ederken çizgi çizmesin
        self.speed(0)                           # Animasyonsuz, anında hareket
        # Top her karede x ve y yönünde ne kadar ilerleyecek?
        # dx pozitifse sağa, negatifse sola gider.
        # dy pozitifse yukarı, negatifse aşağı gider.
        self.dx = config.BALL_START_SPEED       # Yatay hız (başlangıçta sağa doğru)
        self.dy = config.BALL_START_SPEED       # Dikey hız (başlangıçta yukarı doğru)

    def move(self):
        """Her karede çağrılır. TODO: goto(xcor() + dx, ycor() + dy)."""
        # İpucu: xcor() topun şu anki x konumunu, ycor() y konumunu verir.
        pass                                    # Kodu yazınca bu satırı sil

    def bounce_y(self):
        """Üst/alt duvara çarpınca. TODO: dy işaretini ters çevir."""
        # İpucu: dy'yi -1 ile çarparsan yukarı giden top aşağı döner (veya tersi).
        pass

    def bounce_x(self):
        """Rakete çarpınca. TODO: dx işaretini ters çevir ve BALL_SPEED_UP ile hızlandır."""
        # İpucu: dx'i -1 ile çarp (yön değişir), sonra dx ve dy'yi BALL_SPEED_UP ile çarp (hızlanır).
        pass

    def reset_position(self, direction):
        """Sayıdan sonra topu ortaya al.

        direction: 1 ise sağa, -1 ise sola doğru başlar (sayıyı yiyen tarafa servis).
        TODO: goto(0, 0), dx/dy'yi başlangıç hızına döndür.
        """
        # İpucu: dx = BALL_START_SPEED * direction  -> yönü direction belirler.
        # Not: Bu metodun adı "reset" değil çünkü Turtle'ın kendi reset() metodu var;
        # aynı ismi kullanırsak onu ezer ve beklenmedik hatalar çıkabilir.
        pass
