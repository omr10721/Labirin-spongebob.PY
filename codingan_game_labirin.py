#step 1: import modules
from pygame import * #game 2D python
import math #buat ngejar karakter lain
font.init()
ukuranfont = font.Font(None,50) 
warna_biru = (0, 27, 255)
teks_menang = ukuranfont.render("Kamu menang!!!",True,warna_biru)
warna_merah = (240, 0, 0)
teks_kalah = ukuranfont.render("kamu kalah :(",True,warna_merah)
#step 2: buat kelas
class karakter(sprite.Sprite):
    #karakteristik
    def __init__(self, filename, x,y,width,height,player_speed):
        # Call for the class (Sprite) constructor:
        sprite.Sprite.__init__(self)

        # every sprite must store the image property
        self.image = transform.scale(image.load(filename), (width, height))
        self.speed = player_speed
        self.gerak = None
        # every sprite must have the rect property – the rectangle it is fitted in
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    #method
    #draw karakternya ke dalam screen
    def draw(self):
        screen.blit(self.image, (self.rect.x, self.rect.y))
    def nabrak(self, karakter_lain):
        return self.rect.colliderect(karakter_lain)

#kelas untuk karakter dikejar (kontrol)
class karakter_target(karakter):
    #method untuk kontrol
    def control(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 50: #K_a
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 50: #K_d
            self.rect.x += self.speed

        if keys[K_UP] and self.rect.y > 5: #K_w
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 5: #K_s
            self.rect.y += self.speed

#kelas pengejar
class karakter_pengejar(karakter):
    def kejar(self, character):
         #kita akan buat karakter kita mengejar
        dx = character.rect.x - self.rect.x
        dy = character.rect.y - self.rect.y

        distance = math.hypot(dx, dy)
        if distance != 0:
            dx /= distance
            dy /= distance
            self.rect.x += dx * self.speed #5 = speed karakter yg ngejar
            self.rect.y += dy * self.speed #5 = speed karakter yg ngejar
    def automatic_move(self,batas_atas,batas_bawah):
        #cek apakah enemy di batasan atas

        if self.rect.y > batas_atas:
            #jika enemy di atas nanti kebawah
            self.gerak = "down"

        if self.rect.y < batas_bawah:
            #jika enemy di bawah nanti keatas
            self.gerak = "up"

        #cek jika betul gerakan = atas/bawah
        if self.gerak == 'down':
            self.rect.y += self.speed
        else: 
            self.rect.y -= self.speed
class dinding():
    #karakteristik dinding
    def __init__(self, x, y, width, height, warna):
        #cara bikin persegi
        self.rect = Rect(x,y,width,height)
        self.warna = warna

    #method dinding
    def show(self):
        draw.rect(screen, self.warna, self.rect)

    #method dinding untuk kena dinding/ngga
    def nabrak(self, karakter_lain):
        return self.rect.colliderect(karakter_lain)
#step 3: buat screen
win_width = 750
win_height = 500

screen = display.set_mode((win_width,win_height))

img_background = "Background.png"
background = transform.scale(image.load(img_background), (win_width, win_height))


#step 4: upload karakter
#karakter yang ngejar
mr_crab_w = 50
mr_crab_h = 50
mr_crab_s = 2
mr_crab = karakter_pengejar("Mr_crab spongeboob.png",225,70,mr_crab_w,mr_crab_h,mr_crab_s)

plankton_w = 50
plankton_h = 50
plankton_s = 8
#karakter yang dikejar
plankton = karakter_target("Plankton spongeboob.png", 350,450,plankton_w,plankton_h,plankton_s)
warna_dinding = (50,146,255)
dinding1 = dinding(0,50,250,10,warna_dinding)
dinding2 = dinding(350,50,500,10,warna_dinding)
dinding3 = dinding(0,50,10,500,warna_dinding)
dinding4 = dinding(740,50,10,500,warna_dinding)
dinding5 = dinding(0,490,300,10,warna_dinding)
dinding6 = dinding(400,490,350,10,warna_dinding)
dinding7 = dinding(300,370,10,500,warna_dinding)
dinding8 = dinding(150,370,150,10,warna_dinding)
dinding9 = dinding(150,370,10,70,warna_dinding)
dinding10 = dinding(400,300,10,300,warna_dinding)
dinding11 = dinding(150,300,250,10,warna_dinding)
dinding12 = dinding(0,200,500,10,warna_dinding)
dinding13 = dinding(500,200,10,200,warna_dinding)
#step 5: buat permainan
fps = time.Clock() #frame per second -> fps(200) #akan ada 200 frame setiap detik -> menentukan lag / gak
game_start = True

#selama permainan di mulai
while game_start:
    #tampilin background
    screen.blit(background, (0,0))

    #tampilin karakter
    mr_crab.draw()
    plankton.draw()

    plankton.control() #bergerak
    dinding1.show()
    dinding2.show()
    dinding3.show()
    dinding4.show()
    dinding5.show()
    dinding6.show()
    dinding7.show()
    dinding8.show()
    dinding9.show()
    dinding10.show()
    dinding11.show()
    dinding12.show()
    dinding13.show()
    mr_crab.kejar(plankton)
    #peraturan
    for e in event.get():
        #jika kita pencet tombol silang x
        if e.type == QUIT:
            quit()
    if dinding1.nabrak(plankton) or dinding2.nabrak(plankton) or dinding3.nabrak(plankton) or dinding4.nabrak(plankton) or dinding5.nabrak(plankton) or dinding6.nabrak(plankton) or dinding7.nabrak(plankton) or dinding8.nabrak(plankton) or dinding9.nabrak(plankton) or dinding10.nabrak(plankton) or dinding11.nabrak(plankton) or dinding12.nabrak(plankton) or dinding13.nabrak(plankton):
        plankton.rect.x = 350
        plankton.rect.y = 450
    if ( 250 < plankton.rect.x < 350) and plankton.rect.y < 50:
        screen.blit(teks_menang,(250,250))
        mr_crab.speed = 0
        plankton.speed = 0
    if plankton.nabrak(mr_crab):
        screen.blit(teks_kalah,(250,250))
        mr_crab.speed = 0
        plankton.speed = 0
    display.update()
    fps.tick(60) #selama 1 detik, akan ada 60 frames yg di play



