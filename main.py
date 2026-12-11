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
    screen = Screen()
    screen.setup(width=config.SCREEN_WIDTH, height=config.SCREEN_HEIGHT)
    screen.bgcolor(config.BG_COLOR)                                         # Arka planı siyah yap
    screen.title(config.SCREEN_TITLE)                                       # Pencere başlığını yaz
    # tracer(0): Turtle normalde her küçük hareketi anında çizer, bu da oyunu yavaşlatır.
    # 0 vererek otomatik çizimi kapatıyoruz; her karenin sonunda screen.update() ile kendimiz çizeceğiz.
    screen.tracer(0)
    return screen                                                    # Hazır pencereyi çağırana geri ver


def bind_keys(screen, left, right):
    """Klavye tuşlarını raketlere bağlar.

    Her tuş için iki olay var: basılınca (onkeypress) ve bırakılınca (onkeyrelease).
    Bunlar sadece raketin "tuş basılı mı?" bayrağını değiştirir; asıl hareket oyun döngüsünde olur.
    """
    screen.listen()                                                 # Pencere klavyeyi dinlemeye başlasın
    screen.onkeypress(left.press_up, config.LEFT_UP_KEY)            # W basıldı -> sol raket yukarı gitmeye başlar
    screen.onkeyrelease(left.release_up, config.LEFT_UP_KEY)        # W bırakıldı -> durur
    screen.onkeypress(left.press_down, config.LEFT_DOWN_KEY)        # S basıldı -> sol raket aşağı gitmeye başlar
    screen.onkeyrelease(left.release_down, config.LEFT_DOWN_KEY)    # S bırakıldı -> durur
    screen.onkeypress(right.press_up, config.RIGHT_UP_KEY)          # Yukarı ok -> sağ raket yukarı
    screen.onkeyrelease(right.release_up, config.RIGHT_UP_KEY)
    screen.onkeypress(right.press_down, config.RIGHT_DOWN_KEY)      # Aşağı ok -> sağ raket aşağı
    screen.onkeyrelease(right.release_down, config.RIGHT_DOWN_KEY)


def hits_paddle(ball, paddle):
    """Top bu rakete değiyor mu? Değiyorsa True, değmiyorsa False döndürür."""
    # Topun kenarının raketin ön yüzüne değdiği x mesafesi (merkezden):
    #   350 - 10 (raketin yarı genişliği) - 10 (topun yarıçapı) = 330
    contact_x = config.PADDLE_X_OFFSET - config.PADDLE_HALF_WIDTH - config.BALL_RADIUS
    # abs() = mutlak değer: abs(-335) = 335. Böylece sol (-) ve sağ (+) raketi aynı formülle kontrol ederiz.
    # Top 330 ile 360 arasındaysa raketin hizasındadır. Üst sınırı biraz geniş tutuyoruz çünkü
    # top hızlandıkça bir karede 10-20 piksel atlayabilir ve dar bir aralığı ıskalayabilir.
    in_x_range = contact_x <= abs(ball.xcor()) <= config.PADDLE_X_OFFSET + config.BALL_RADIUS
    # Dikeyde: top ile raketin merkezleri arasındaki fark, raketin yarı boyu + topun yarıçapından küçükse
    # top raketin üst ve alt ucu arasındadır (uçlarına sürtünmesi de sayılır).
    in_y_range = abs(ball.ycor() - paddle.ycor()) < config.PADDLE_HALF_HEIGHT + config.BALL_RADIUS
    return in_x_range and in_y_range    # İkisi de doğruysa çarpışma var


def check_collisions(ball, left, right, scoreboard):
    """Tek karedeki tüm çarpışma ve sayı kontrolleri."""

    # --- 1) Üst ve alt duvar ------------------------------------------------
    wall_y = config.SCREEN_HEIGHT / 2 - config.BALL_RADIUS    # 300 - 10 = 290: topun kenarı duvara değdiği an
    # Sadece "top duvarı geçti" demek yetmez; "VE hâlâ duvara doğru gidiyor" da diyoruz.
    # Yoksa top duvarın biraz ötesindeyken her karede tekrar tekrar sekip duvara yapışabilir.
    if ball.ycor() > wall_y and ball.dy > 0:            # Üst duvarı geçti ve yukarı gidiyor
        ball.bounce_y()                                 # Aşağı sektir
    elif ball.ycor() < -wall_y and ball.dy < 0:         # Alt duvarı geçti ve aşağı gidiyor
        ball.bounce_y()                                 # Yukarı sektir

    # --- 2) Raketler --------------------------------------------------------
    # Yön kontrolü (dx > 0 / dx < 0) burada da aynı sebeple var: top sektikten sonra
    # bir sonraki karede hâlâ raketin içindeyse ikinci kez sekip geri dönmesin.
    if ball.dx > 0 and ball.xcor() > 0 and hits_paddle(ball, right):    # Sağa gidiyor, sağ tarafta, sağ rakete değdi
        ball.bounce_x()                                                 # Sola sektir (ve hızlandır)
    elif ball.dx < 0 and ball.xcor() < 0 and hits_paddle(ball, left):   # Sola gidiyor, sol tarafta, sol rakete değdi
        ball.bounce_x()                                                 # Sağa sektir (ve hızlandır)

    # --- 3) Sayı (top raketi geçip ekrandan çıktı mı?) ----------------------
    if ball.xcor() > config.SCREEN_WIDTH / 2:           # Top sağ kenardan çıktı -> sağ oyuncu kaçırdı
        scoreboard.left_point()                         # Sol oyuncu sayı alır
        ball.reset_position(1)                          # Top ortadan, kaçıran oyuncuya (sağa) servis edilir
        left.reset_position()                           # İki raket de ortaya döner
        right.reset_position()
    elif ball.xcor() < -config.SCREEN_WIDTH / 2:        # Top sol kenardan çıktı -> sol oyuncu kaçırdı
        scoreboard.right_point()                        # Sağ oyuncu sayı alır
        ball.reset_position(-1)                         # Top sola servis edilir
        left.reset_position()
        right.reset_position()


def main():
    """Oyunu başlatan ana fonksiyon."""
    screen = setup_screen()                     # Pencereyi hazırla
    left = Paddle(-config.PADDLE_X_OFFSET)      # Sol raketi x = -350'de oluştur
    right = Paddle(config.PADDLE_X_OFFSET)      # Sağ raketi x = +350'de oluştur
    ball = Ball()                               # Topu ortada (0, 0) oluştur
    scoreboard = Scoreboard()                   # Skor tabelasını oluştur ve "0 0" yaz
    bind_keys(screen, left, right)              # Raket tuşlarını bağla

    # Oyunun durumu. Sözlük (dict) kullanıyoruz çünkü içteki fonksiyonlar (toggle_pause, restart)
    # bu değerleri DEĞİŞTİRECEK. Sözlüğün içini değiştirmek için "nonlocal" yazmaya gerek kalmaz.
    state = {
        "paused": False,    # Oyun duraklatıldı mı?
        "over": False,      # Biri kazandı, oyun bitti mi?
    }

    def toggle_pause():
        """P tuşu: oyun duruyorsa devam ettirir, devam ediyorsa durdurur."""
        if state["over"]:                       # Oyun bittiyse duraklatmanın anlamı yok
            return
        state["paused"] = not state["paused"]   # not True -> False, not False -> True (tersine çevir)
        if state["paused"]:
            scoreboard.show_paused()            # Ortaya "Duraklatıldı" yaz
        else:
            scoreboard.hide_paused()            # Yazıyı sil, skoru yeniden yaz
        screen.update()                         # tracer(0) açık; değişikliği ekrana kendimiz çizdiriyoruz

    def restart():
        """R tuşu: skoru sıfırlar, topu ve raketleri ortaya alır, oyunu baştan başlatır."""
        scoreboard.reset_scores()               # Skor 0-0, ekrandaki tüm yazılar silinir
        left.reset_position()                   # Raketleri ortala
        right.reset_position()
        ball.reset_position(1)                  # Top ortadan sağa doğru servis edilir
        ball.showturtle()                       # Oyun bittiğinde gizlenmişti; tekrar görünür yap
        state["paused"] = False
        state["over"] = False
        screen.update()

    screen.onkeypress(toggle_pause, config.PAUSE_KEY)   # P -> duraklat / devam
    screen.onkeypress(restart, config.RESTART_KEY)      # R -> yeniden başlat

    # game_loop, main'in İÇİNDE tanımlı bir fonksiyon.
    # Bu sayede yukarıdaki screen, ball, left, right, scoreboard, state değişkenlerine doğrudan erişebilir.
    def game_loop():
        """Oyunun bir karesi: hareket et, çarpışmaları kontrol et, ekranı çiz."""
        # Oyun duraklatılmışsa ya da bitmişse hiçbir şeyi hareket ettirmiyoruz,
        # ama döngüyü DURDURMUYORUZ. Böylece R veya P'ye basınca oyun kaldığı yerden sorunsuz devam eder.
        if not state["paused"] and not state["over"]:
            left.update()                                       # 1) Basılı tuşa göre raketleri kaydır
            right.update()
            ball.move()                                         # 2) Topu bir adım ilerlet
            check_collisions(ball, left, right, scoreboard)     # 3) Duvar/raket/sayı kontrolü

            winner = scoreboard.winner()                        # 4) Kazanan var mı? (yoksa None döner)
            if winner:                                          # Kazanan varsa...
                ball.hideturtle()                               # ...ortadaki topu gizle (yazının üstünde durmasın)
                scoreboard.game_over(winner)                    # ...ekrana "kazandı" yaz
                state["over"] = True                            # ...oyunu bitti olarak işaretle

            screen.update()                                     # 5) Bu karedeki değişiklikleri ekrana çiz

        # FRAME_DELAY_MS milisaniye sonra game_loop'u tekrar çağır.
        # "while True" yerine bunu kullanıyoruz çünkü while döngüsü pencereyi kilitler
        # ve tuş basışları algılanmaz. ontimer ise pencereye nefes aldırır.
        screen.ontimer(game_loop, config.FRAME_DELAY_MS)

    game_loop()         # İlk kareyi başlat; sonrası ontimer ile kendi kendine devam eder
    screen.mainloop()   # Pencereyi açık tut ve olayları (tuş, zamanlayıcı) dinlemeye devam et. Programın son satırı olmalı.


# Bu dosya doğrudan çalıştırılırsa ("python main.py") main() fonksiyonunu çağır.
# Başka bir dosya bu dosyayı import ederse oyun kendiliğinden başlamaz.
if __name__ == "__main__":
    main()
