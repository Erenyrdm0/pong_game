"""Oyunun tüm sabit ayarları tek yerde durur.

Bir değeri (hız, boyut, renk) değiştirmek istediğinde sadece bu dosyaya dokunursun.
Python'da BÜYÜK_HARFLE yazılan değişkenler "sabit" (değişmeyecek değer) anlamına gelir.
Bu sadece bir isimlendirme alışkanlığıdır; Python bunu zorlamaz.
"""

# ---------------------------------------------------------------------------
# Ekran ayarları
# ---------------------------------------------------------------------------
SCREEN_WIDTH = 800             # Pencerenin genişliği (piksel)
SCREEN_HEIGHT = 600            # Pencerenin yüksekliği (piksel)
SCREEN_TITLE = "Pong"          # Pencerenin üst çubuğunda görünen başlık
BG_COLOR = "black"             # Arka plan rengi
FG_COLOR = "white"             # Raket, top ve yazıların rengi (ön plan)

# ---------------------------------------------------------------------------
# Raket (paddle) ayarları
# ---------------------------------------------------------------------------
PADDLE_X_OFFSET = 350          # Raketin merkezden sağa/sola uzaklığı (sol raket -350, sağ raket +350)
PADDLE_STRETCH_LEN = 5         # Turtle'ın "square" şekli 20x20 pikseldir; 5 kat uzatınca boy 100 piksel olur
PADDLE_STRETCH_WID = 1         # Genişlik 1 kat, yani 20 piksel kalır
PADDLE_SPEED = 7               # Tuş basılı tutulduğu sürece raketin HER KAREDE kaç piksel kayacağı

# ---------------------------------------------------------------------------
# Top ayarları
# ---------------------------------------------------------------------------
BALL_START_SPEED = 3           # Topun her karede x ve y yönünde attığı adım (piksel)
BALL_SPEED_UP = 1.1            # Top rakete her çarptığında hızı bu sayıyla çarpılır (%10 hızlanma)

# ---------------------------------------------------------------------------
# Çarpışma hesapları için ölçüler
# ---------------------------------------------------------------------------
# Bu değerler elle yazılmıyor, yukarıdaki ayarlardan HESAPLANIYOR.
# Böylece raketin boyunu değiştirirsen çarpışma ölçüleri de kendiliğinden güncellenir.
TURTLE_BASE_SIZE = 20                                       # Turtle'ın hazır şekilleri (square, circle) 20x20 pikseldir
BALL_RADIUS = TURTLE_BASE_SIZE / 2                          # Topun yarıçapı: 20 / 2 = 10 piksel
PADDLE_HALF_WIDTH = PADDLE_STRETCH_WID * TURTLE_BASE_SIZE / 2    # Raketin yarı genişliği: 1 * 20 / 2 = 10 piksel (merkezden ön yüzüne)
PADDLE_HALF_HEIGHT = PADDLE_STRETCH_LEN * TURTLE_BASE_SIZE / 2   # Raketin yarı boyu: 5 * 20 / 2 = 50 piksel (merkezden üst/alt ucuna)

# ---------------------------------------------------------------------------
# Oyun döngüsü ayarları
# ---------------------------------------------------------------------------
FRAME_DELAY_MS = 16            # İki kare arasındaki bekleme (milisaniye). 1000 / 16 ≈ 60 kare/saniye
WINNING_SCORE = 5              # Bu skora ilk ulaşan oyuncu kazanır

# ---------------------------------------------------------------------------
# Kontrol tuşları (Turtle'ın tanıdığı tuş isimleri)
# ---------------------------------------------------------------------------
LEFT_UP_KEY = "w"              # Sol oyuncu: yukarı
LEFT_DOWN_KEY = "s"            # Sol oyuncu: aşağı
RIGHT_UP_KEY = "Up"            # Sağ oyuncu: yukarı ok tuşu
RIGHT_DOWN_KEY = "Down"        # Sağ oyuncu: aşağı ok tuşu
PAUSE_KEY = "p"                # Oyunu duraklat / devam ettir
RESTART_KEY = "r"              # Skoru sıfırlayıp oyunu baştan başlat
