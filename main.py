"""Giriş noktası: ekranı kurar, nesneleri oluşturur, oyun döngüsünü çalıştırır.

Çalıştırmak için:  python main.py
"""

from turtle import Screen           # Screen = oyun penceresi (tuval)

import config                       # Tüm ayarlar
from ball import Ball               # ball.py dosyasındaki Ball sınıfı
from paddle import Paddle           # paddle.py dosyasındaki Paddle sınıfı
from scoreboard import Scoreboard   # scoreboard.py dosyasındaki Scoreboard sınıfı


def setup_screen():
    """Oyun penceresini oluşturur ve ayarlarını yapar."""
    screen = Screen()                                                       # Pencereyi oluştur (ya da varsa onu al)
    screen.setup(width=config.SCREEN_WIDTH, height=config.SCREEN_HEIGHT)    # Pencere boyutunu ayarla
    screen.bgcolor(config.BG_COLOR)                                         # Arka planı siyah yap
    screen.title(config.SCREEN_TITLE)                                       # Pencere başlığını yaz
    # tracer(0): Turtle normalde her küçük hareketi anında çizer, bu da oyunu yavaşlatır.
    # 0 vererek otomatik çizimi kapatıyoruz; her karenin sonunda screen.update() ile kendimiz çizeceğiz.
    screen.tracer(0)
    return screen                                                           # Hazır pencereyi çağırana geri ver


def bind_keys(screen, left, right):
    """Klavye tuşlarını raketlerin hareket metotlarına bağlar."""
    screen.listen()                                                 # Pencerenin klavyeyi dinlemesini başlat
    # onkeypress(fonksiyon, tuş): o tuşa basılınca fonksiyonu çağır.
    # Dikkat: left.move_up yazıyoruz, left.move_up() DEĞİL.
    # Parantezsiz yazınca fonksiyonun kendisini veriyoruz; Turtle onu tuşa basılınca çağıracak.
    screen.onkeypress(left.move_up, config.LEFT_UP_KEY)             # W -> sol raket yukarı
    screen.onkeypress(left.move_down, config.LEFT_DOWN_KEY)         # S -> sol raket aşağı
    screen.onkeypress(right.move_up, config.RIGHT_UP_KEY)           # Yukarı ok -> sağ raket yukarı
    screen.onkeypress(right.move_down, config.RIGHT_DOWN_KEY)       # Aşağı ok -> sağ raket aşağı


def check_collisions(ball, left, right, scoreboard):
    """Tek karedeki tüm çarpışma ve sayı kontrolleri.

    TODO:
      1. Duvar:  abs(ball.ycor()) > SCREEN_HEIGHT/2 - 10  -> ball.bounce_y()
      2. Raket:  top raketin x hizasında VE ball.distance(paddle) < 50 -> ball.bounce_x()
                 (dx yönüne bak ki aynı rakete iki kez çarpmasın)
      3. Sayı:   ball.xcor() > SCREEN_WIDTH/2  -> scoreboard.left_point(), ball.reset_position(1)
                 ball.xcor() < -SCREEN_WIDTH/2 -> scoreboard.right_point(), ball.reset_position(-1)
    """
    # abs() = mutlak değer. abs(-290) = 290. Böylece üst ve alt duvarı tek kontrolle yakalarız.
    # distance() = Turtle'ın hazır metodu; iki nesne arasındaki mesafeyi piksel olarak verir.
    pass


def main():
    """Oyunu başlatan ana fonksiyon."""
    screen = setup_screen()                     # Pencereyi hazırla
    left = Paddle(-config.PADDLE_X_OFFSET)      # Sol raketi x = -350'de oluştur
    right = Paddle(config.PADDLE_X_OFFSET)      # Sağ raketi x = +350'de oluştur
    ball = Ball()                               # Topu ortada (0, 0) oluştur
    scoreboard = Scoreboard()                   # Skor tabelasını oluştur ve "0 0" yaz
    bind_keys(screen, left, right)              # Klavye kontrollerini bağla

    # game_loop, main'in İÇİNDE tanımlı bir fonksiyon.
    # Bu sayede yukarıdaki screen, ball, left, right, scoreboard değişkenlerine doğrudan erişebilir.
    def game_loop():
        """Oyunun bir karesi: hareket et, çarpışmaları kontrol et, ekranı çiz."""
        ball.move()                                         # 1) Topu bir adım ilerlet
        check_collisions(ball, left, right, scoreboard)     # 2) Duvar/raket/sayı kontrolü
        screen.update()                                     # 3) Bu karedeki değişiklikleri ekrana çiz

        winner = scoreboard.winner()                        # 4) Kazanan var mı? (yoksa None döner)
        if winner:                                          # Kazanan varsa...
            scoreboard.game_over(winner)                    # ...ekrana "kazandı" yaz
            return                                          # ...ve fonksiyondan çık; bir sonraki kare planlanmaz, oyun durur
        # Kazanan yoksa: FRAME_DELAY_MS milisaniye sonra game_loop'u tekrar çağır.
        # "while True" yerine bunu kullanıyoruz çünkü while döngüsü pencereyi kilitler
        # ve tuş basışları algılanmaz. ontimer ise pencereye nefes aldırır.
        screen.ontimer(game_loop, config.FRAME_DELAY_MS)

    game_loop()         # İlk kareyi başlat; sonrası ontimer ile kendi kendine devam eder
    screen.mainloop()   # Pencereyi açık tut ve olayları (tuş, zamanlayıcı) dinlemeye devam et. Programın son satırı olmalı.


# Bu dosya doğrudan çalıştırılırsa ("python main.py") main() fonksiyonunu çağır.
# Başka bir dosya bu dosyayı import ederse oyun kendiliğinden başlamaz.
if __name__ == "__main__":
    main()
