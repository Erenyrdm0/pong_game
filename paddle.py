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
        # Tuşların şu an basılı olup olmadığını tutan bayraklar (True = basılı, False = değil).
        # Raketi tuşa basıldığı anda değil, oyun döngüsünün her karesinde bu bayraklara bakarak hareket ettiriyoruz.
        # Neden? İşletim sistemi aynı anda sadece BİR tuşun basılı tutulmasını "tekrarlar".
        # İki oyuncu birlikte tuşa basınca birinin raketi dururdu. Bayraklarla ikisi de akıcı hareket eder.
        self.up_pressed = False
        self.down_pressed = False

    def _max_y(self):
        """Raketin merkezinin çıkabileceği en yüksek y değerini hesaplar.

        Başındaki "_" işareti: bu metot sınıfın içinde kullanılmak için yazıldı,
        dışarıdan (main.py'den) çağrılması beklenmiyor demektir.
        """
        # Turtle bir nesnenin konumunu MERKEZİNE göre tutar. Raketin üst kenarı
        # ekranın üst kenarına (y = 300) değdiğinde merkezi 300 - 50 = 250'de olur.
        # PADDLE_HALF_HEIGHT (50) config.py'de hesaplanıyor; aynı hesabı burada tekrar yazmıyoruz.
        return config.SCREEN_HEIGHT / 2 - config.PADDLE_HALF_HEIGHT    # 600 / 2 - 50 = 250

    # --- Tuş olayları: sadece bayrakları değiştirir, raketi hareket ettirmez -------------
    def press_up(self):
        """Yukarı tuşuna basıldı."""
        self.up_pressed = True

    def release_up(self):
        """Yukarı tuşu bırakıldı."""
        self.up_pressed = False

    def press_down(self):
        """Aşağı tuşuna basıldı."""
        self.down_pressed = True

    def release_down(self):
        """Aşağı tuşu bırakıldı."""
        self.down_pressed = False

    def update(self):
        """Oyun döngüsü bunu her karede çağırır: basılı tuşa göre raketi bir adım kaydırır."""
        # İki tuş birden basılıysa ikisi de çalışır ve birbirini götürür; raket yerinde kalır.
        if self.up_pressed:
            self.move_up()
        if self.down_pressed:
            self.move_down()

    # --- Asıl hareket ---------------------------------------------------------------------
    def move_up(self):
        """Raketi yukarı taşı; ekranın üstünden dışarı çıkmasına izin verme."""
        new_y = self.ycor() + config.PADDLE_SPEED           # Şu anki y'ye adım miktarını ekle (yukarı = y artar)
        # min(a, b) küçük olanı döndürür. new_y sınırı aşarsa (ör. 255), sınır (250) seçilir.
        # Böylece raket tam kenara yapışır, dışarı taşmaz.
        new_y = min(new_y, self._max_y())
        self.goto(self.xcor(), new_y)                        # x aynı kalır, sadece y değişir

    def move_down(self):
        """Raketi aşağı taşı; ekranın altından dışarı çıkmasına izin verme."""
        new_y = self.ycor() - config.PADDLE_SPEED           # Adım miktarını çıkar (aşağı = y azalır)
        # max(a, b) büyük olanı döndürür. Alt sınır üst sınırın eksilisidir (-250).
        # new_y -255 olursa -250 seçilir.
        new_y = max(new_y, -self._max_y())
        self.goto(self.xcor(), new_y)                        # x aynı kalır, sadece y değişir

    def reset_position(self):
        """Yeni sayıdan sonra raketi ortaya al."""
        self.goto(self.xcor(), 0)              # x aynı kalsın (sol/sağ tarafında), y'yi 0'a (ortaya) çek
