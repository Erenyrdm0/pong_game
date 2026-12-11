# Pong

Python'un yerleşik **Turtle** kütüphanesiyle yazılmış, iki kişilik klasik Pong oyunu.

## Gereksinimler

- Python 3.8 veya üzeri
- Ek paket gerekmez. Turtle, Python ile birlikte gelir.
  (Linux'ta `tkinter` eksikse: `sudo apt install python3-tk`)

## Çalıştırma

```bash
git clone https://github.com/Erenyrdm0/pong_game.git
cd pong_game
python main.py        # Windows'ta: py main.py
```

## Kontroller

| Tuş        | Görev                          |
|------------|--------------------------------|
| `W` / `S`  | Sol raket yukarı / aşağı       |
| `↑` / `↓`  | Sağ raket yukarı / aşağı       |
| `P`        | Duraklat / devam et            |
| `R`        | Skoru sıfırla, yeniden başla   |

Tuşlar basılı tutulabilir ve iki oyuncu aynı anda oynayabilir.

## Kurallar

- Top üst ve alt duvarlardan seker.
- Rakibinin raketini geçen top sana 1 puan kazandırır.
- Top rakete her çarptığında %10 hızlanır. Sayıdan sonra hız sıfırlanır.
- **5** puana ilk ulaşan oyuncu kazanır.

## Proje yapısı

```
pong_game/
├── main.py        # Giriş noktası: ekran, tuşlar, oyun döngüsü, çarpışma kontrolleri
├── config.py      # Tüm ayarlar: ekran boyutu, hızlar, tuşlar, kazanma skoru
├── paddle.py      # Paddle sınıfı: raket hareketi ve ekran sınırları
├── ball.py        # Ball sınıfı: top hareketi, sekme, servis
└── scoreboard.py  # Scoreboard sınıfı: skor, duraklatma ve oyun sonu yazıları
```

## Ayarları değiştirme

Bütün sayılar `config.py` dosyasında durur. Örnekler:

- `WINNING_SCORE = 5` ile oyun kaç puana kadar sürsün
- `BALL_START_SPEED = 3` ile topun başlangıç hızı
- `BALL_SPEED_UP = 1.1` ile her raket vuruşunda hızlanma oranı
- `PADDLE_SPEED = 7` ile raketin her karede kaç piksel kayacağı
- `PADDLE_STRETCH_LEN = 5` ile raketin boyu (5 × 20 = 100 piksel)

Çarpışma ölçüleri bu değerlerden otomatik hesaplanır.
