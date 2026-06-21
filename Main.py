from pygame import *


class GameSprite(sprite.Sprite):
   #konstruktor kelas
   def __init__(self, player_image, player_x, player_y, player_speed,width, height):
       super().__init__()
       # setiap sprite harus menyimpan properti image - gambar
       self.image = transform.scale(image.load(player_image), (width, height))
       self.speed = player_speed
       # setiap sprite harus menyimpan properti rect - persegi panjang di mana sprite tersebut dituliskan
       self.rect = self.image.get_rect()
       self.rect.x = player_x
       self.rect.y = player_y


   def reset(self):
       window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_r(self):
        keys = key.get_pressed()
        if keys [K_UP] and self.rect.y >5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed
    def update_1(self):
        keys = key.get_pressed()
        if keys [K_w] and self.rect.y >5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height - 80:
            self.rect.y += self.speed


back = (200, 255, 255)
win_width = 600
win_height = 500
window = display.set_mode((win_width, win_height))
window.fill(back)


game =True
finish = False
clock = time.Clock()
FPS = 60

racket1 = Player('racket.png', 30, 200, 4, 50, 150) 
racket2 = Player('racket.png', 520, 200, 4, 50, 150)

ball = GameSprite('tenis_ball.png', 200, 200, 4, 50, 50)

font.init()
gamefont = font.Font(None, 35)
lose1 = gamefont.render('PLAYER 1 LOSE!', True, (180, 0, 0))
lose2 = gamefont.render('PLAYER 2 LOSE!' , True, (180, 0, 0))

speed_x = 3
speed_y = 3

while game:
    # 1. EVENT LOOP (Hanya untuk mendeteksi tombol keluar/X jendela)
    for e in event.get():
        if e.type == QUIT:
            game = False

    # 2. GAME LOOP (Semua logika ini SEJAJAR dengan 'for e in event', bukan di dalamnya)
    if finish != True:
        window.fill(back)
        
        # Gerakkan raket
        racket1.update_1()
        racket2.update_r()
        
        # Gerakkan bola secara konstan tiap frame
        ball.rect.x += speed_x
        ball.rect.y += speed_y
            
        # Logika pantulan raket (Cukup balikkan speed_x saja agar pantulannya natural)
        if sprite.collide_rect(racket1, ball) or sprite.collide_rect(racket2, ball):
            speed_x *= -1
            
        # Pantulan dinding atas dan bawah
        if ball.rect.y > win_height - 50 or ball.rect.y < 0:
           speed_y *= -1

        # Kondisi kalah Player 1
        if ball.rect.x < 0:
           finish = True
           window.blit(lose1, (200, 200))

        # Kondisi kalah Player 2
        if ball.rect.x > win_width:
           finish = True
           window.blit(lose2, (200, 200))

        # Gambar ulang semua objek ke layar
        racket1.reset()
        racket2.reset()
        ball.reset()


    display.update()
    clock.tick(FPS)
       