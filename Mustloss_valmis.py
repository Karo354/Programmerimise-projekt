"""Oluline info:
Projekti teema: luua tekstipõhine fantaasiamäng, milles tuleb võitmiseks vastata 9 küsimusele ja edukalt navigeerida lossi kolm korrust.
Projekti autorid: Fiona Valkenklau ja Karoliine Torp
Projekti allikad:
https://www.rapidtables.com/web/color/RGB_Color.html?color=DA97EF
https://www.pygame.org/
https://www.youtube.com/watch?v=0tt_VP-aias
https://www.youtube.com/watch?v=75rTWlZEKgQ
https://www.youtube.com/watch?v=BwWHXN2rZHQ
https://opensource.com/article/17/12/game-python-add-a-player
https://www.geeksforgeeks.org/python/pygame-tutorial/
https://pygame.readthedocs.io/en/latest/rect/rect.html?hl=en-US
https://www.geeksforgeeks.org/python/collision-detection-in-pygame/?hl=en-US
https://learn.yorkcs.com/2019/10/15/pygame-basics-an-improved-game-loop/?hl=en-US
https://youtu.be/v_linpA7uXo?si=BMgqKmbOd32yWFUO 
https://www.geeksforgeeks.org/python/how-to-create-buttons-in-a-game-using-pygame/
https://www.pygame.org/docs/"""

import pygame
import sys
import time

"""ekraani loomine"""
pygame.init()
pikkus, kõrgus = 700, 570
ekraan = pygame.display.set_mode((pikkus, kõrgus))
pygame.display.set_caption("Teksti põhine fantaasiamäng")
kell = pygame.time.Clock()

"""Akna ikoon(kui fail on olemas)"""
try:
    ikoon= pygame.image.load("raamat_ikoon.png")
    pygame.display.set_icon(ikoon)
except pygame.error:
    pass

"""Värvid"""
hele= [211, 101, 245]
tume = [182, 7, 168]
valge = (255, 255, 255)
must = (0, 0, 0)
tausta_varv = (238, 183, 255)
kasti_varv = (230, 147, 255)
nupu_varv = (238, 183, 255)
värv_aktiivne = (218, 151, 239)
värv_passiivne = kasti_varv

"""Fondid"""
font = pygame.font.Font(None, 26)
font_suur = pygame.font.SysFont('timesnewroman', 35)
font0 = pygame.font.SysFont('timesnewroman', 30)
font1 = pygame.font.SysFont('timesnewroman', 25)

"""konstandid"""
kivi_laius, kivi_kõrgus = 25, 19
kapp_laius, kapp_kõrgus = 16, 13
kast_laius, kast_kõrgus = 20, 14
pink_laius, pink_kõrgus = 25, 14
post_laius, post_kõrgus = 20, 30
liikumise_kiirus = 160.0

"""pildid"""
tegelase_pilt_vasak = pygame.transform.scale(pygame.image.load("tile008.png"), (28, 28))
tegelase_pilt_parem = pygame.transform.scale(pygame.image.load("tile004.png"), (28, 28))
kivi_pilt = pygame.transform.scale(pygame.image.load("tile.tile.png"), (kivi_laius, kivi_kõrgus))
kapp_pilt = pygame.transform.scale(pygame.image.load("kapp.png"), (kapp_laius, kapp_kõrgus))
kast_pilt = pygame.transform.scale(pygame.image.load("Kast (2).png"), (kast_laius, kast_kõrgus))
pink_pilt = pygame.transform.scale(pygame.image.load("tool.png"), (pink_laius, pink_kõrgus))
post_pilt = pygame.transform.scale(pygame.image.load("post.png"), (post_laius, post_kõrgus))

"""Nuppude asukohad:"""
"""Algusekraani nupud"""
mängi_nupp = pygame.Rect(150, 250, 150, 50)
lõpeta_nupp = pygame.Rect(400, 250, 150, 50)

"""Tutorial ja mängu nupud"""
Nupp_liikumine = pygame.Rect(135, 308, 420, 46)
Nupp_uksed = pygame.Rect(135, 382, 420, 46)
Nupp_TAGASI = pygame.Rect(290, 496, 110, 57)
Nupp_MÄNG = pygame.Rect(290, 496, 110, 57)
nupp_edasi = pygame.Rect(530, 410, 110, 57)
nupp_tagasi = pygame.Rect(60, 410, 110, 57)

"""Teksti sisestamine"""
user_tekst = 'Aa'
sisestus = pygame.Rect(180, 114, 200, 36)
active = False


class Ese:
    def __init__(self, x, y, pilt, laius, kõrgus):
        self.pilt = pilt
        self.rect = pygame.Rect(0, 0, laius, kõrgus)
        self.rect.topleft = (x, y)
    
    def joonista(self, ekraan):
        ekraan.blit(self.pilt, self.rect)

class Kivi(Ese):
    def __init__(self, x, y, pilt2):
        super().__init__(x, y, pilt2, kivi_laius, kivi_kõrgus)

class Kapp(Ese):
    def __init__(self, x, y, pilt3):
        super().__init__(x, y, pilt3, kapp_laius, kapp_kõrgus)

class Kast(Ese):
    def __init__(self, x, y, pilt4):
        super().__init__(x, y, pilt4, kast_laius, kast_kõrgus)

class Pink(Ese):
    def __init__(self, x, y, pilt5):
        super().__init__(x, y, pilt5, pink_laius, pink_kõrgus)

class Post(Ese):
    def __init__(self, x, y, pilt6):
        super().__init__(x, y, pilt6, post_laius, post_kõrgus)
        
        
class Tegelane:
    def __init__(self, x, y, pilt_vasak, pilt_parem, algsuund="parem"):
        self.pilt_vasak = pilt_vasak
        self.pilt_parem = pilt_parem
        self.pilt = pilt_vasak if algsuund == "vasak" else pilt_parem
        self.rect = pygame.Rect(0, 0, 28, 28)
        self.rect.center = (x, y)
        self.alg_x = float(self.rect.x)
        self.alg_y = float(self.rect.y)
        self.siht_x = float(self.rect.x)
        self.siht_y = float(self.rect.y)
    
    """Vahetab tegelase pildi suunda vastavalt käsule"""
    def määra_vaade(self, suund):
        if suund in ("vasak", "vasakule", "left"):
            self.pilt = self.pilt_vasak
        elif suund in ("parem", "paremale", "right"):
            self.pilt = self.pilt_parem
    
    """Siht"""
    def sea_siht(self, dx, dy):
        self.siht_x = max(0.0, min(pikkus - self.rect.width, self.alg_x + dx))
        self.siht_y = max(0.0, min(kõrgus - self.rect.height, self.alg_y + dy))
    
    def määra_asukoht(self, keskpunkt_x, keskpunkt_y):
        self.rect.center = (keskpunkt_x, keskpunkt_y)
        self.alg_x = float(self.rect.x)
        self.alg_y = float(self.rect.y)
        self.siht_x = float(self.rect.x)
        self.siht_y = float(self.rect.y)
    
    """ Leiame uued koordinaadid vektori valemiga """
    def uuenda(self, dt, kivid):
        vx = self.siht_x - self.alg_x
        vy = self.siht_y - self.alg_y
        kaugus = (vx ** 2 + vy ** 2) ** 0.5
        if kaugus <= 0.5:
            self.alg_x = self.siht_x
            self.alg_y = self.siht_y
            self.rect.topleft = (round(self.alg_x), round(self.alg_y))
            return

        """ Ühikvektor praegusest asukohast uueni """
        samm = min(kaugus, liikumise_kiirus * dt)
        ux = vx / kaugus
        uy = vy / kaugus

        """ Liiguta X-teljel ja kontrolli seinu """
        uus_x = self.alg_x + ux * samm
        proovi_rect = self.rect.copy()
        proovi_rect.x = round(uus_x)
        if any(proovi_rect.colliderect(kivi.rect) for kivi in kivid):
            self.siht_x = self.alg_x
        else:
            self.alg_x = uus_x

        """ Liiguta Y-teljel ja kontrolli seinu """
        uus_y = self.alg_y + uy * samm
        proovi_rect = self.rect.copy()
        proovi_rect.x = round(self.alg_x)
        proovi_rect.y = round(uus_y)
        if any(proovi_rect.colliderect(kivi.rect) for kivi in kivid):
            self.siht_y = self.alg_y
        else:
            self.alg_y = uus_y

        self.rect.topleft = (round(self.alg_x), round(self.alg_y))
    
    def joonista(self, ekraan):
        ekraan.blit(self.pilt, self.rect)

"""Loob tegelased"""
tegelane_3 = Tegelane(660, 536, tegelase_pilt_vasak, tegelase_pilt_parem, algsuund="vasak")
tegelane_2 = Tegelane(40, 60, tegelase_pilt_vasak, tegelase_pilt_parem)
tegelane_1 = Tegelane(40, 530, tegelase_pilt_vasak, tegelase_pilt_parem)

"""Uksed esimese, teise ja kolmanda korruse vahel"""
uks_3_2 = pygame.Rect(660, 50, 25, 38)
uks_2_1 = pygame.Rect(15, 513, 25, 38)
uks_lõpp = pygame.Rect(660, 228, 25, 38)


"""Kolmanda korruse esemete loomine"""
"""kapid"""
kapp_3 = Kapp(175, 456, kapp_pilt)
kapp_3_2 = Kapp(525, 190, kapp_pilt)
kapp_3_3 = Kapp(660, 380, kapp_pilt)
kapp_3_4 = Kapp(645, 380, kapp_pilt)
kapp_3_5 = Kapp(630, 380, kapp_pilt)
kapp_3_6 = Kapp(190, 456, kapp_pilt)
kapp_3_7 = Kapp(335, 380, kapp_pilt)
kapp_3_8 = Kapp(475, 329, kapp_pilt)
kapp_3_9 = Kapp(25, 247, kapp_pilt)
kapp_3_10 = Kapp(535, 28, kapp_pilt)
"""kastid"""
kast_3 = Kast(655, 465, kast_pilt)
kast_3_2 = Kast(635, 456, kast_pilt)
kast_3_3 = Kast(275, 19, kast_pilt)
kast_3_4 = Kast(655, 114, kast_pilt)
kast_3_5 = Kast(380, 133, kast_pilt)
kast_3_6 = Kast(360, 133, kast_pilt)
kast_3_7 = Kast(25, 304, kast_pilt)
kast_3_8 = Kast(200, 266, kast_pilt)
kast_3_9 = Kast(430, 295, kast_pilt)
kast_3_10 = Kast(380, 462, kast_pilt)
"""pingid"""
pink_3 = Pink(25, 456, pink_pilt)
pink_3_2 = Pink(200, 19, pink_pilt)
pink_3_3 = Pink(225, 19, pink_pilt)
pink_3_4 = Pink(420, 456, pink_pilt)
"""postid"""
post_3 = Post(655, 178, post_pilt)
post_3_2 = Post(655, 447, post_pilt)
post_3_3 = Post(225, 125, post_pilt)
post_3_4 = Post(25, 370, post_pilt)
post_3_5 = Post(525, 10, post_pilt)
post_3_6 = Post(430, 275, post_pilt)
post_3_7 = Post(25, 9, post_pilt)
post_3_8 = Post(400, 446, post_pilt)

esemed_3 = [ post_3, post_3_2, post_3_3, post_3_4, post_3_5, post_3_6, post_3_7, post_3_8,
             kapp_3, kapp_3_2, kapp_3_3, kapp_3_4, kapp_3_5, kapp_3_6, kapp_3_7, kapp_3_8,
            kapp_3_9, kapp_3_10, kast_3, kast_3_2, kast_3_3, kast_3_4, kast_3_5, kast_3_6,
            kast_3_7, kast_3_8, kast_3_9, kast_3_10, pink_3, pink_3_2, pink_3_3, pink_3_4,
]

"""Teise korruse esemete loomine"""
"""postid"""
post_2 = Post(655, 198, post_pilt)
post_2_2 = Post(500, 68, post_pilt)
post_2_3 = Post(355, 370, post_pilt)
post_2_4 = Post(355, 199, post_pilt)
post_2_5 = Post(25, 294, post_pilt)
post_2_6 = Post(150, 104, post_pilt)
post_2_7 = Post(365, 9, post_pilt)
post_2_8 = Post(340, 9, post_pilt)
post_2_9 = Post(205, 370, post_pilt)
post_2_10 = Post(305, 476, post_pilt)
"""kapid"""
kapp_2 = Kapp(495, 152, kapp_pilt)
kapp_2_2 = Kapp(510, 152, kapp_pilt)
kapp_2_3 = Kapp(535, 399, kapp_pilt)
kapp_2_3_2 = Kapp(520, 399, kapp_pilt)
kapp_2_4 = Kapp(310, 380, kapp_pilt)
kapp_2_5 = Kapp(280, 380, kapp_pilt)
kapp_2_6 = Kapp(295, 380, kapp_pilt)
kapp_2_7 = Kapp(250, 380, kapp_pilt)
kapp_2_8 = Kapp(265, 380, kapp_pilt)
kapp_2_9 = Kapp(25, 145, kapp_pilt)
"""kastid"""
kast_2 = Kast(655, 537, kast_pilt)
kast_2_2 = Kast(635, 537, kast_pilt)
kast_2_2_2 = Kast(350, 390, kast_pilt)
kast_2_3 = Kast(275, 19, kast_pilt)
kast_2_3_2 = Kast(255, 19, kast_pilt)
kast_2_4 = Kast(505, 86, kast_pilt)
kast_2_5 = Kast(380, 114, kast_pilt)
kast_2_6 = Kast(360, 114, kast_pilt)
kast_2_7 = Kast(25, 314, kast_pilt)
kast_2_8 = Kast(45, 304, kast_pilt)
kast_2_9 = Kast(65, 304, kast_pilt)
kast_2_10 = Kast(525, 342, kast_pilt)
"""pingid"""
pink_2 = Pink(25, 475, pink_pilt)
pink_2_2 = Pink(25, 133, pink_pilt)
pink_2_3 = Pink(350, 218, pink_pilt)
pink_2_4 = Pink(325, 209, pink_pilt)
pink_2_5 = Pink(298, 500, pink_pilt)

esemed_2 = [
    post_2, post_2_2, post_2_3, post_2_4, post_2_5, post_2_6, post_2_7, post_2_8, post_2_9, post_2_10,
    kapp_2, kapp_2_2, kapp_2_3, kapp_2_3_2, kapp_2_4, kapp_2_5, kapp_2_6, kapp_2_7, kapp_2_8, kapp_2_9,
    kast_2, kast_2_2, kast_2_2_2, kast_2_3, kast_2_3_2, kast_2_4, kast_2_5, kast_2_6, kast_2_7, kast_2_8, kast_2_9, kast_2_10,
    pink_2, pink_2_2, pink_2_3, pink_2_4, pink_2_5   
]

"""Esimese korruse esemete loomine"""
"""kapid"""
kapp_1 = Kapp(175, 437, kapp_pilt)
kapp_1_2 = Kapp(192, 437, kapp_pilt)
kapp_1_3 = Kapp(209, 437, kapp_pilt)
kapp_1_4 = Kapp(410, 190, kapp_pilt)
kapp_1_5 = Kapp(25, 190, kapp_pilt)
kapp_1_6 = Kapp(40, 190, kapp_pilt)
kapp_1_7 = Kapp(55, 190, kapp_pilt)
kapp_1_8 = Kapp(575, 19, kapp_pilt)
kapp_1_9 = Kapp(590, 19, kapp_pilt)
kapp_1_10 = Kapp(605, 19, kapp_pilt)
kapp_1_11 = Kapp(575, 225, kapp_pilt)
"""kastid"""
kast_1 = Kast(505, 28, kast_pilt)
kast_1_2 = Kast(465, 19, kast_pilt)
kast_1_3 = Kast(480, 28, kast_pilt)
kast_1_4 = Kast(175, 323, kast_pilt)
kast_1_7 = Kast(235, 323, kast_pilt)
kast_1_8 = Kast(255, 333, kast_pilt)
kast_1_9 = Kast(655, 19, kast_pilt)
kast_1_10 = Kast(640, 22, kast_pilt)
kast_1_11 = Kast(128, 468, kast_pilt)
"""pingid"""
pink_1 = Pink(175, 19, pink_pilt)
pink_1_2 = Pink(200, 19, pink_pilt)
pink_1_3 = Pink(225, 209, pink_pilt)
pink_1_4 = Pink(375, 520, pink_pilt)
"""postid"""
post_1 = Post(130, 446, post_pilt)
post_1_2 = Post(255, 310, post_pilt)
post_1_3 = Post(575, 199, post_pilt)
post_1_4 = Post(505, 9, post_pilt)
post_1_5 = Post(485, 9, post_pilt)
post_1_6 = Post(25, 313, post_pilt)
post_1_7 = Post(25, 9, post_pilt)
post_1_8 = Post(655, 370, post_pilt)
post_1_9 = Post(280, 104, post_pilt)
post_1_10 = Post(425, 332, post_pilt)

esemed_1 = [
    post_1, post_1_2, post_1_3, post_1_4, post_1_5, post_1_6, post_1_7, post_1_8, post_1_9, post_1_10,
    kapp_1, kapp_1_2, kapp_1_3, kapp_1_4, kapp_1_5, kapp_1_6, kapp_1_7, kapp_1_8, kapp_1_9, kapp_1_10, kapp_1_11,
    kast_1, kast_1_2, kast_1_3, kast_1_4, kast_1_7, kast_1_8, kast_1_9, kast_1_10, kast_1_11,
    pink_1, pink_1_2, pink_1_3, pink_1_4
]

def lisa_rida(kivid, x, y, arv, pilt):
    for i in range(arv):
        kivid.append(Kivi(x + i * kivi_laius, y, pilt))

def lisa_veerg(kivid, x, y, arv, pilt):
    for i in range(arv):
        kivid.append(Kivi(x, y + i * kivi_kõrgus, pilt))

"""Kolmanda korruse loomine"""
def loo_korrus_kolm(pikkus, kõrgus, pilt):
    kivid = []
    
    for x in range(0, pikkus, kivi_laius):
        kivid.append(Kivi(x, 0, pilt))
        kivid.append(Kivi(x, kõrgus - kivi_kõrgus, pilt))
    
    for y in range(kivi_kõrgus, kõrgus - kivi_kõrgus, kivi_kõrgus):
        kivid.append(Kivi(0, y, pilt))
        kivid.append(Kivi(pikkus - kivi_laius, y, pilt))
    
    """3_korrus"""
    """read"""
    """1-3"""
    lisa_rida(kivid, x=25, y=437, arv=3, pilt=pilt)
    lisa_rida(kivid, x=150, y=437, arv=21, pilt=pilt)
    lisa_rida(kivid, x=25, y=285, arv=3, pilt=pilt)
    """4-7"""
    lisa_rida(kivid, x=25, y=361, arv=4, pilt=pilt)
    lisa_rida(kivid, x=175, y=361, arv=8, pilt=pilt)
    lisa_rida(kivid, x=425, y=361, arv=3, pilt=pilt)
    lisa_rida(kivid, x=575, y=361, arv=4, pilt=pilt)
    """8-10"""
    lisa_rida(kivid, x=75, y=304, arv=5, pilt=pilt)
    lisa_rida(kivid, x=175, y=247, arv=10, pilt=pilt)
    lisa_rida(kivid, x=400, y=266, arv=7, pilt=pilt)
    """11-15"""
    lisa_rida(kivid, x=75, y=152, arv=6, pilt=pilt)
    lisa_rida(kivid, x=200, y=114, arv=8, pilt=pilt)
    lisa_rida(kivid, x=400, y=171, arv=11, pilt=pilt)
    lisa_rida(kivid, x=475, y=95, arv=3, pilt=pilt)
    lisa_rida(kivid, x=600, y=95, arv=3, pilt=pilt)
    """veerud"""
    """1-3"""
    lisa_veerg(kivid, x=150, y=456, arv=3, pilt=pilt)
    lisa_veerg(kivid, x=525, y=456, arv=1, pilt=pilt)
    lisa_veerg(kivid, x=525, y=513, arv=2, pilt=pilt)
    """4-7"""
    lisa_veerg(kivid, x=275, y=304, arv=3, pilt=pilt)
    lisa_veerg(kivid, x=350, y=380, arv=3, pilt=pilt)
    lisa_veerg(kivid, x=450, y=285, arv=4, pilt=pilt)
    lisa_veerg(kivid, x=550, y=323, arv=4, pilt=pilt)
    """8-10"""
    lisa_veerg(kivid, x=175, y=266, arv=2, pilt=pilt)
    lisa_veerg(kivid, x=200, y=209, arv=2, pilt=pilt)
    lisa_veerg(kivid, x=500, y=190, arv=2, pilt=pilt)
    """11-16"""
    lisa_veerg(kivid, x=75, y=57, arv=5, pilt=pilt)
    lisa_veerg(kivid, x=200, y=133, arv=1, pilt=pilt)
    lisa_veerg(kivid, x=250, y=95, arv=1, pilt=pilt)
    lisa_veerg(kivid, x=250, y=19, arv=2, pilt=pilt)
    lisa_veerg(kivid, x=400, y=76, arv=5, pilt=pilt)
    lisa_veerg(kivid, x=500, y=19, arv=4, pilt=pilt)
    
    return kivid

"""Teise korruse loomine"""
def loo_korrus_kaks(pikkus, kõrgus, pilt):
    kivid = []
    
    for x in range(0, pikkus, kivi_laius):
        kivid.append(Kivi(x, 0, pilt))
        kivid.append(Kivi(x, kõrgus - kivi_kõrgus, pilt))
    
    for y in range(kivi_kõrgus, kõrgus - kivi_kõrgus, kivi_kõrgus):
        kivid.append(Kivi(0, y, pilt))
        kivid.append(Kivi(pikkus - kivi_laius, y, pilt))
        
    """2_korrus"""
    """read"""
    """1-3"""
    lisa_rida(kivid, x=25, y=456, arv=5, pilt=pilt)
    lisa_rida(kivid, x=125, y=361, arv=11, pilt=pilt)
    lisa_rida(kivid, x=25, y=285, arv=7, pilt=pilt)
    """4-7"""
    lisa_rida(kivid, x=325, y=266, arv=3, pilt=pilt)
    lisa_rida(kivid, x=275, y=190, arv=5, pilt=pilt)
    lisa_rida(kivid, x=150, y=209, arv=6, pilt=pilt)
    lisa_rida(kivid, x=25, y=114, arv=4, pilt=pilt)
    """8-10"""
    lisa_rida(kivid, x=150, y=95, arv=13, pilt=pilt)
    lisa_rida(kivid, x=400, y=114, arv=3, pilt=pilt)
    lisa_rida(kivid, x=475, y=57, arv=4, pilt=pilt)
    """11-15"""
    lisa_rida(kivid, x=475, y=133, arv=3, pilt=pilt)
    lisa_rida(kivid, x=525, y=190, arv=2, pilt=pilt)
    lisa_rida(kivid, x=625, y=190, arv=2, pilt=pilt)
    lisa_rida(kivid, x=500, y=380, arv=3, pilt=pilt)
    lisa_rida(kivid, x=425, y=475, arv=6, pilt=pilt)
    
    """veerud"""
    """2-3"""
    lisa_veerg(kivid, x=125, y=475, arv=2, pilt=pilt)
    lisa_veerg(kivid, x=225, y=380, arv=2, pilt=pilt)
    """4-7"""
    lisa_veerg(kivid, x=325, y=380, arv=9, pilt=pilt)
    lisa_veerg(kivid, x=550, y=399, arv=5, pilt=pilt)
    lisa_veerg(kivid, x=500, y=285, arv=5, pilt=pilt)
    lisa_veerg(kivid, x=525, y=209, arv=5, pilt=pilt)
    """8-10"""
    lisa_veerg(kivid, x=525, y=152, arv=8, pilt=pilt)
    lisa_veerg(kivid, x=475, y=76, arv=3, pilt=pilt)
    lisa_veerg(kivid, x=125, y=76, arv=5, pilt=pilt)
    """11-13"""
    lisa_veerg(kivid, x=125, y=209, arv=2, pilt=pilt)
    lisa_veerg(kivid, x=375, y=209, arv=3, pilt=pilt)
    lisa_veerg(kivid, x=325, y=285, arv=4, pilt=pilt)
    
    return kivid

"""Esimese korruse loomine"""
def loo_korrus_üks(pikkus, kõrgus, pilt):
    kivid = []
    
    for x in range(0, pikkus, kivi_laius):
        kivid.append(Kivi(x, 0, pilt))
        kivid.append(Kivi(x, kõrgus - kivi_kõrgus, pilt))
    
    for y in range(kivi_kõrgus, kõrgus - kivi_kõrgus, kivi_kõrgus):
        kivid.append(Kivi(0, y, pilt))
        kivid.append(Kivi(pikkus - kivi_laius, y, pilt))

    """1_korrus"""
    """read"""
    """1-3"""
    lisa_rida(kivid, x=25, y=437, arv=5, pilt=pilt)
    lisa_rida(kivid, x=150, y=418, arv=6, pilt=pilt)
    lisa_rida(kivid, x=225, y=437, arv=3, pilt=pilt)
    """4-7"""
    lisa_rida(kivid, x=275, y=323, arv=6, pilt=pilt)
    lisa_rida(kivid, x=175, y=304, arv=5, pilt=pilt)
    lisa_rida(kivid, x=100, y=304, arv=2, pilt=pilt)
    lisa_rida(kivid, x=25, y=304, arv=1, pilt=pilt)
    """8-11"""
    lisa_rida(kivid, x=25, y=171, arv=8, pilt=pilt)
    lisa_rida(kivid, x=200, y=190, arv=4, pilt=pilt)
    lisa_rida(kivid, x=375, y=171, arv=2, pilt=pilt)
    lisa_rida(kivid, x=125, y=95, arv=13, pilt=pilt)
    """12-14"""
    lisa_rida(kivid, x=575, y=190, arv=4, pilt=pilt)
    lisa_rida(kivid, x=575, y=361, arv=1, pilt=pilt)
    lisa_rida(kivid, x=650, y=361, arv=1, pilt=pilt)
    
    """veerud"""
    """1-3"""
    lisa_veerg(kivid, x=150, y=437, arv=3, pilt=pilt)
    lisa_veerg(kivid, x=150, y=266, arv=5, pilt=pilt)
    lisa_veerg(kivid, x=150, y=19, arv=2, pilt=pilt)
    """4-6"""
    lisa_veerg(kivid, x=550, y=19, arv=7, pilt=pilt)
    lisa_veerg(kivid, x=525, y=19, arv=7, pilt=pilt)
    lisa_veerg(kivid, x=425, y=114, arv=12, pilt=pilt)
    """7-9"""
    lisa_veerg(kivid, x=400, y=342, arv=11, pilt=pilt)
    lisa_veerg(kivid, x=425, y=494, arv=3, pilt=pilt)
    lisa_veerg(kivid, x=550, y=190, arv=14, pilt=pilt)
        
    return kivid

""""""
kivid_1 = loo_korrus_üks(pikkus, kõrgus, kivi_pilt)
kivid_2 = loo_korrus_kaks(pikkus, kõrgus, kivi_pilt)
kivid_3 = loo_korrus_kolm(pikkus, kõrgus, kivi_pilt)

"""Kolmanda korruse seinad ja esemed"""
def sein_3():
    ekraan.fill((72, 71, 72))
    for kivi in kivid_3:
        kivi.joonista(ekraan)

    for ese in esemed_3:
        ese.joonista(ekraan)

    pygame.draw.rect(ekraan, (72, 71, 72), (675, 38, 25, 38), 0)
    
"""Teise korruse seinad ja esemed"""
def sein_2():
    ekraan.fill((72, 71, 72))
    for kivi in kivid_2:
        kivi.joonista(ekraan)

    for ese in esemed_2:
        ese.joonista(ekraan)
        
    pygame.draw.rect(ekraan, (72, 71, 72),(0, 38, 25, 38), 0)
    pygame.draw.rect(ekraan, (72, 71, 72),(0, 513, 25, 38), 0)
  
"""Esimese korruse seinad ja esemed"""
def sein_1():
    ekraan.fill((72, 71, 72))
    for kivi in kivid_1:
        kivi.joonista(ekraan)

    for ese in esemed_1:
        ese.joonista(ekraan)

    pygame.draw.rect(ekraan, (72, 71, 72),(675, 228, 25, 38), 0)
    pygame.draw.rect(ekraan, (72, 71, 72),(0, 513, 25, 38), 0)
    

"""Kolmanda korruse käsud"""
def täida_käsk_3(käsk):
    osad = käsk.strip().lower().split()
    if not osad:
        return "Tühi käsk."

    if osad[0] in ("go", "move", "mine", "liigu", "astu"):
        osad = osad[1:]

    if not osad:
        return "Sisesta suund (vasakule, paremale, üles, alla, left, right, up, down)."

    suund = osad[0]
    vahemaa = 40.0

    tx, ty = tegelane_3.rect.centerx, tegelane_3.rect.centery
    dx, dy = 0.0, 0.0

    if suund in ("left", "vasakule", "vasak", "a"):
        if 200 <= tx <= 500 and 0 <= ty <= 100:
            dx = -2 * vahemaa
        elif 100 <= tx <= 200 and 0 <= ty <= 150:
            dx = -2 * vahemaa
        elif 0 < tx <= 200 and 150 <= ty <= 300:
            dx = -2 * vahemaa
        elif 0 <= tx <= 350 and 375 <= ty <= 450:
            dx = -0.5 * vahemaa
        elif 25 <= tx <= 200 and 300 <= ty <= 350:
            dx = -2 * vahemaa
        elif 400 <= tx <= 700 and 100 <= ty <= 150:
            dx = -1.5 * vahemaa
        elif 200 <= tx <= 400 and 100 <= ty <= 250:
            dx = -2 * vahemaa
        elif 200 <= tx <= 550 and 450 <= ty <= 600:
            dx = -5 * vahemaa
        elif 200 <= tx <= 700 and 250 <= ty <= 350:
            dx = -2 * vahemaa
        elif 350 <= tx <= 700 and 350 <= ty <= 450:
            dx = -2 * vahemaa
        else:
            dx = -vahemaa
    elif suund in ("right", "paremale", "parem", "d"):
        if 200 <= tx <= 500 and 0 < ty < 100:
            dx = 2 * vahemaa
        elif 100 <= tx <= 200 and 0 < ty < 150:
            dx = 2 * vahemaa
        elif 0 < tx <= 200 and 150 <= ty <= 300:
            dx = 2 * vahemaa
        elif 0 <= tx <= 350 and 375 <= ty <= 450:
            dx = 0.5 * vahemaa
        elif 25 <= tx <= 200 and 300 <= ty <= 350:
            dx = 2 * vahemaa
        elif 400 <= tx <= 700 and 100 <= ty <= 150:
            dx = 1.5 * vahemaa
        elif 200 <= tx <= 400 and 100 <= ty <= 250:
            dx = 2 * vahemaa
        elif 200 <= tx <= 550 and 450 <= ty <= 600:
            dx = 5 * vahemaa
        elif 200 <= tx <= 700 and 250 <= ty <= 350:
            dx = 2 * vahemaa
        elif 350 <= tx <= 700 and 350 <= ty <= 450:
            dx = 2 * vahemaa
        else:
            dx = vahemaa
    elif suund in ("up", "üles", "ules", "w"):
        if 0 < tx <= 100 and 0 < ty <= 150:
            dy = -2 * vahemaa
        elif 500 <= tx <= 700 and 0 <= ty <= 100:
            dy = -0.3 * vahemaa
        elif 200 <= tx <= 700 and 250 <= ty <= 350:
            dy = -2 * vahemaa
        elif 350 <= tx <= 700 and 350 <= ty <= 450:
            dy = -2 * vahemaa
        else:
            dy = -vahemaa
    elif suund in ("down", "alla", "s"):
        if 0 < tx < 100 and 0 < ty < 150:
            dy = 2 * vahemaa
        elif 500 <= tx <= 700 and 0 <= ty <= 100:
            dy = 0.3 * vahemaa
        elif 200 <= tx <= 700 and 250 <= ty <= 350:
            dy = 2 * vahemaa
        elif 350 <= tx <= 700 and 350 <= ty <= 450:
            dy = 2 * vahemaa
        else:
            dy = vahemaa
    else:
        return f"Tundmatu suund: {suund}"

    if suund in ("vasak", "vasakule", "left", "a"):
        tegelane_3.määra_vaade("vasak")
    elif suund in ("parem", "paremale", "right", "d"):
        tegelane_3.määra_vaade("parem")

    tegelane_3.sea_siht(dx, dy)
    return f"Liigun: {suund}"

"""Teise korruse käsud"""
def täida_käsk_2(käsk):
    osad = käsk.strip().lower().split()
    if not osad:
        return "Tühi käsk."

    if osad[0] in ("go", "move", "mine", "liigu", "astu"):
        osad = osad[1:]

    if not osad:
        return "Sisesta suund (vasakule, paremale, üles, alla, left, right, up, down)."

    suund = osad[0]
    vahemaa = 40.0
        
    tx, ty = tegelane_2.rect.centerx, tegelane_2.rect.centery    
    dx, dy = 0.0, 0.0
    if suund in ("left", "vasakule", "vasak", "a"):
        if 0 <= tx <= 500 and 0 <= ty <= 100:
            dx = -3*vahemaa
        elif 0 < tx <= 350 and 250 <= ty <= 550:
            dx = -3*vahemaa  
        elif 150 <= tx <= 500 and 100 <= ty <= 200:
            dx = -2*vahemaa
        elif 350 <= tx <= 700 and 500 <= ty <= 550:
            dx = -2*vahemaa
        else:
            dx = -vahemaa
    elif suund in ("right", "paremale", "parem", "d"):
        if 0 <= tx <= 500 and 0 < ty < 100:
            dx = 3*vahemaa
        elif 0 < tx <= 350 and 250 <= ty <= 550:
            dx = 3*vahemaa
        elif 150 <= tx <= 500 and 100 <= ty <= 200:
            dx = 2*vahemaa            
        elif 350 <= tx <= 700 and 500 <= ty <= 550:
            dx = 2*vahemaa
        else:
            dx = vahemaa
    elif suund in ("up", "üles", "ules", "w"):
        if 0 <= tx <= 350 and 250 <= ty <= 550:
            dy = -2*vahemaa
        elif 500 <= tx <= 700 and 50 <= ty <= 200:
            dy = -2*vahemaa
        elif 350 <= tx <= 550 and 200 <= ty <= 500:
            dy = -3*vahemaa  
        elif 550 <= tx <= 700 and 200 <= ty <= 500:
            dy = -3*vahemaa
        else:
            dy = -vahemaa
    elif suund in ("down", "alla", "s"):
        if 0 <= tx <= 350 and 250 <= ty <= 550:
            dy = 2*vahemaa
        elif 500 <= tx <= 700 and 50 <= ty <= 200:
            dy = 2*vahemaa
        elif 350 <= tx <= 550 and 200 <= ty <= 500:
            dy = 3*vahemaa
        elif 550 <= tx <= 700 and 200 <= ty <= 500:
            dy = 3*vahemaa
        else:
            dy = vahemaa
    else:
        return f"Tundmatu suund: {suund}"
    
    if suund in ("vasak", "vasakule", "left"):
        tegelane_2.määra_vaade(suund)
    elif suund in ("parem", "paremale", "right"):
        tegelane_2.määra_vaade(suund)
    
    tegelane_2.sea_siht(dx, dy)
    return f"Liigun: {suund}"

"""Esimese korruse käsud"""
def täida_käsk_1(käsk):
    osad = käsk.strip().lower().split()
    if not osad:
        return "Tühi käsk."

    if osad[0] in ("go", "move", "mine", "liigu", "astu"):
        osad = osad[1:]

    if not osad:
        return "Sisesta suund (vasakule, paremale, üles, alla, left, right, up, down)."

    suund = osad[0]
    vahemaa = 40.0
        
    tx, ty = tegelane_1.rect.centerx, tegelane_1.rect.centery    
    dx, dy = 0.0, 0.0
    if suund in ("left", "vasakule", "vasak", "a"):
        if 0 < tx <= 450 and 100 <= ty <= 200:
            dx = -3*vahemaa
        elif 150 <= tx <= 550 and 0 <= ty <= 100:
            dx = -3*vahemaa
        elif 0 <= tx <= 400 and 450 <= ty <= 550:
            dx = -3*vahemaa
        elif 0 <= tx <= 150 and 350 <= ty <= 450:
            dx = -0.5*vahemaa
        elif 150 <= tx <= 400 and 350 <= ty <= 450:
            dx = -2*vahemaa
        elif 0 <= tx <= 400 and 200 <= ty <= 300:
            dx = -3*vahemaa
        elif 450 <= tx <= 550 and 200 <= ty <= 600:
            dx = -2*vahemaa
        else:
            dx = -vahemaa
    elif suund in ("right", "paremale", "parem", "d"):
        if 0 < tx <= 450 and 100 <= ty <= 200:
            dx = 3*vahemaa
        elif 150 <= tx <= 550 and 0 <= ty <= 100:
            dx = 3*vahemaa
        elif 0 <= tx <= 400 and 450 <= ty <= 550:
            dx = 3*vahemaa
        elif 0 <= tx <= 150 and 350 <= ty <= 450:
            dx = 0.5*vahemaa
        elif 150 <= tx <= 400 and 350 <= ty <= 450:
            dx = 2*vahemaa
        elif 0 <= tx <= 400 and 200 <= ty <= 300:
            dx = 3*vahemaa
        elif 450 <= tx <= 550 and 200 <= ty <= 600:
            dx = 2*vahemaa      
        else:
            dx = vahemaa
    elif suund in ("up", "üles", "ules", "w"):
        if 0 <= tx <= 400 and 200 <= ty <= 550:
            dy = -3*vahemaa
        elif 450 <= tx <= 550 and 200 <= ty <= 600:
            dy = -3*vahemaa
        elif 550 <= tx <= 700 and 200 <= ty <= 600:
            dy = -2*vahemaa
        else:
            dy = -vahemaa
    elif suund in ("down", "alla", "s"):
        if 0 <= tx <= 400 and 200 <= ty <= 550:
            dy = 3*vahemaa
        elif 450 <= tx <= 550 and 200 <= ty <= 600:
            dy = 3*vahemaa
        elif 550 <= tx <= 700 and 200 <= ty <= 600:
            dy = 2*vahemaa
        else:
            dy = vahemaa
    else:
        return f"Tundmatu suund: {suund}"
    
    if suund in ("vasak", "vasakule", "left"):
        tegelane_1.määra_vaade(suund)
    elif suund in ("parem", "paremale", "right"):
        tegelane_1.määra_vaade(suund)
    
    tegelane_1.sea_siht(dx, dy)
    return f"Liigun: {suund}"

def joonista_käsuriba(käsu_tekst, teade):
    """ Ülemine poolläbipaistev teateriba"""
    ülemine_riba = pygame.Surface((pikkus, 28), pygame.SRCALPHA)
    ülemine_riba.fill((30, 30, 36, 140))
    ekraan.blit(ülemine_riba, (0, 0))

    teate_riba = font.render(teade, True, (220, 225, 235))
    ekraan.blit(teate_riba, (10, 5))

    """Alumine poolläbipaistev käsuriba"""
    alumine_riba = pygame.Surface((pikkus, 34), pygame.SRCALPHA)
    alumine_riba.fill((30, 30, 36, 160))
    ekraan.blit(alumine_riba, (0, kõrgus - 34))

    käsu_riba = font.render(f"> {käsu_tekst}_", True, (255, 240, 150))
    ekraan.blit(käsu_riba, (10, kõrgus - 26))
    
"""Küsimuste pop-up asukohad"""
küsimuste_alad_3 =[
    pygame.Rect(100, 437, 50, 19),
    pygame.Rect(550, 285, 25, 38),
    pygame.Rect(550, 95, 50, 19),
]

"""Kolmanda korruse küsimused"""
küsimused_3 = [
    ["Kellena töötas J.R.R. Tolkien?", ["Inglise keele õppejõuna", "Keemikuna", "Füüsika õppejõuna", "Koristajana"], 0],
    ["Mis on teoses 'Kääbik' oleva draakoni nimi?", ["Frodo", "Elrond", "Smaug", "Gandalf"], 2],
    ["Mitu liiget oli Sõrmuste vennaskonnas?", ["3", "9", "6", "8"], 1]
]

lahendatud_küsimused_3 = [False] * len(küsimused_3)


küsimuste_alad_2 = [pygame.Rect(125, 513, 25, 38),
                  pygame.Rect(125, 171, 25, 38),
                  pygame.Rect(575, 190, 50, 19)
                  ]

"""Teise korruse küsimused"""
küsimused_2 = [
    ['Mis on "Sõrmuste isanda" ja "Kääbiku" teostes esineva võluri nimi?', ["Albus", "Frodo", "Mystic", "Gandalf"], 3],
    ['Mitu sõrmust anti Sõrmuste loomise ajal haldjatele?', ["6", "3", "4", "9"], 1],
    ['Mitu päkapikku läksid teoses "Kääbik" koos Bilboga retkele Üksiku mäe juurde?', ["3", "10", "13", "9"], 2]
]

"""Kõik kolm küsimust korruse kohta on lahendamata"""
lahendatud_küsimused_2 = [False] * len(küsimused_2)

"""Küsimuste pop-up alad"""
küsimuste_alad_1 = [pygame.Rect(150, 57, 25, 38),
                  pygame.Rect(50, 304, 50, 19),
                  pygame.Rect(600, 361, 50, 19)
                    ]

"""Esimese korruse küsimused"""
küsimused_1 = [
    ['Mis aastal tuli välja J.R.R Tolkieni teos "Kääbik"?', ["1960", "1937", "1973", "1956"], 1],
    [' Milline võlur reetis oma kaaslased ja liitus Sauroniga teoses "Sõrmuste isand"?', ["Saruman", "Saurman", "Gandalf", "Mansaur"], 0],
    ['Millise tähtsa eseme leiab Bilbo teoses "Kääbik" koobastikust?', ["Võlukepi", "Koletise", "Kivi", "Võlusõrmuse"], 3]
]

"""Kõik kolm küsimust korruse kohta on lahendamata"""
lahendatud_küsimused_1 = [False] * len(küsimused_1)


"""Valikvastuste nupud"""
vastuste_nupud = [
    pygame.Rect(135, 150, 430, 40),
    pygame.Rect(135, 200, 430, 40),
    pygame.Rect(135, 250, 430, 40),
    pygame.Rect(135, 300, 430, 40)
]

def ava_quiz3(ekraan, küsimuse_id=0):
    küsimuse_tekst = küsimused_3[küsimuse_id][0]
    valikud = küsimused_3[küsimuse_id][1]
    õige_indeks = küsimused_3[küsimuse_id][2]
    tagasiside = ""

    while True:
        hiir = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for i, nupp in enumerate(vastuste_nupud):
                    if nupp.collidepoint(event.pos):
                        if i == õige_indeks:
                            tagasiside = "ÕIGE!"
                            joonista_küsimustik(ekraan, küsimuse_tekst, valikud, hiir, tagasiside)
                            pygame.display.flip()
                            pygame.event.pump()
                            time.sleep(1.2)
                            return True
                        else:
                            tagasiside = "VALE, proovi uuesti!"
                            joonista_küsimustik(ekraan, küsimuse_tekst, valikud, hiir, tagasiside)
                            pygame.display.flip()
                            pygame.event.pump()
                            time.sleep(1.0)
                            tagasiside = ""

        joonista_küsimustik(ekraan, küsimuse_tekst, valikud, hiir, tagasiside)
        pygame.display.flip()

"""Küsimustiku avamine"""
def ava_quiz2(ekraan, küsimuse_id=0):
    küsimuse_tekst =  küsimused_2[küsimuse_id][0]
    valikud = küsimused_2[küsimuse_id][1]
    õige_indeks = küsimused_2[küsimuse_id][2]
    õige_või_vale = ""
    
    while True:
        hiir = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for i, nupp in enumerate(vastuste_nupud):
                    if nupp.collidepoint(event.pos):
                        if i == õige_indeks:
                            tagasiside = "ÕIGE!"
                            joonista_küsimustik(ekraan, küsimuse_tekst, valikud, hiir, tagasiside)
                            pygame.display.flip()
                            pygame.event.pump()
                            time.sleep(1.2)
                            return True
                        else:
                            tagasiside = "VALE, proovi uuesti!"
                            joonista_küsimustik(ekraan, küsimuse_tekst, valikud, hiir, tagasiside)
                            pygame.display.flip()
                            pygame.event.pump()
                            time.sleep(1)
                            tagasiside = ""

        joonista_küsimustik(ekraan, küsimuse_tekst, valikud, hiir, õige_või_vale)
        pygame.display.flip()
        

"""Küsimustiku avamine"""
def ava_quiz1(ekraan, küsimuse_id=0):
    küsimuse_tekst =  küsimused_1[küsimuse_id][0]
    valikud = küsimused_1[küsimuse_id][1]
    õige_indeks = küsimused_1[küsimuse_id][2]
    õige_või_vale = ""
    
    while True:
        hiir = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for i, nupp in enumerate(vastuste_nupud):
                    if nupp.collidepoint(event.pos):
                        if i == õige_indeks:
                            tagasiside = "ÕIGE!"
                            joonista_küsimustik(ekraan, küsimuse_tekst, valikud, hiir, tagasiside)
                            pygame.display.flip()
                            pygame.event.pump()
                            time.sleep(1.2)
                            return True
                        else:
                            tagasiside = "VALE, proovi uuesti!"
                            joonista_küsimustik(ekraan, küsimuse_tekst, valikud, hiir, tagasiside)
                            pygame.display.flip()
                            pygame.event.pump()
                            time.sleep(1)
                            tagasiside = ""

        joonista_küsimustik(ekraan, küsimuse_tekst, valikud, hiir, õige_või_vale)
        pygame.display.flip()

"""Küsimustiku joonistamine"""
def joonista_küsimustik(ekraan, küsimuse_tekst, valikud, hiir, tagasiside):
    ekraan.fill(hele)

    tekst1 = font_suur.render(küsimuse_tekst, True, valge, wraplength=pikkus-60)
    tekstRect1 = tekst1.get_rect(center=(pikkus // 2, 100))
    ekraan.blit(tekst1, tekstRect1)

    for i, nupp in enumerate(vastuste_nupud):
        pygame.draw.rect(ekraan, tume if nupp.collidepoint(hiir) else valge, nupp)
        valiku_pind = font1.render(valikud[i], True, must)
        valiku_rect = valiku_pind.get_rect(center=nupp.center)
        ekraan.blit(valiku_pind, valiku_rect)

    if tagasiside:
        teate_pind = font_suur.render(tagasiside, True, valge)
        teate_rect = teate_pind.get_rect(center=(pikkus // 2, 370))
        ekraan.blit(teate_pind, teate_rect)

def korruste_vahetus(praegune_korrus, tegelane):
    if praegune_korrus == "Kolmas korrus" and tegelane.rect.colliderect(uks_3_2):
        tegelane_2.määra_asukoht(40, 60)
        tegelane_2.määra_vaade("parem")
        return "Teine korrus", "Liikusid teisele korrusele."
    elif praegune_korrus == "Teine korrus" and tegelane.rect.colliderect(uks_2_1):
        tegelane_1.määra_asukoht(40, 530)
        tegelane_1.määra_vaade("parem")
        return "Esimene korrus", "Liikusid esimesele korrusele."
    elif praegune_korrus == "Esimene korrus" and tegelane.rect.colliderect(uks_lõpp):
        return "Lõpetatud", "Mäng läbi!"
    return praegune_korrus, None

"""Algus ekraan"""
def algus_ekraan():
    hiir = pygame.mouse.get_pos()
    ekraan.fill((226, 129, 255))
    
    """Raamid"""
    pygame.draw.rect(ekraan,[153, 8, 141],[46, 46, 600, 480], 4)
    pygame.draw.rect(ekraan,[198, 40, 185],[42, 42, 600, 480], 4)
    pygame.draw.rect(ekraan,[221, 59, 208],[38, 38, 600, 480], 4)
    pygame.draw.rect(ekraan,[250, 100, 238],[34, 34, 600, 480], 4)
    
    """Ülemine tekst"""
    tekst1 = font_suur.render('Kas soovid mängida?', True,(111, 4, 144))
    ekraan.blit(tekst1, (190, 150))
    
    """Nuppude raamid"""
    pygame.draw.rect(ekraan,[221, 59, 208],[142, 242, 150, 50],4)
    pygame.draw.rect(ekraan,[153, 8, 141],[146, 246, 150, 50],4)
    pygame.draw.rect(ekraan,[221, 59, 208],[392, 242, 150, 50],4)
    pygame.draw.rect(ekraan,[153, 8, 141],[396, 246, 150, 50],4)
    
    """Nupud"""
    pygame.draw.rect(ekraan, tume if mängi_nupp.collidepoint(hiir) else hele, mängi_nupp)
    pygame.draw.rect(ekraan, tume if lõpeta_nupp.collidepoint(hiir) else hele, lõpeta_nupp)
    
    mängi_tekst = font_suur.render("Mängi", True, (111, 4, 144))
    lõpeta_tekst = font_suur.render("Lõpeta", True,(111, 4, 144))
    
    ekraan.blit(mängi_tekst, (180, 257))
    ekraan.blit(lõpeta_tekst, (425, 257))

"""Tekstikast"""
def joonista_tekstikast():
    värv = värv_aktiivne if active else värv_passiivne
    pygame.draw.rect(ekraan, värv, sisestus, 0)
    pygame.draw.rect(ekraan, must, sisestus, 2)
    tekst = font1.render(user_tekst, True, must)
    ekraan.blit(tekst, (sisestus.x + 5, sisestus.y + 6))

"""Õpetuse menüü"""
def tutorial_menüü():
    ekraan.fill(tausta_varv)
    pygame.draw.rect(ekraan, kasti_varv, [10, 228, 680, 342], 0)
    
    tekst1 = font0.render('Vali mida soovid uurida:', True, must)
    tekstRect1 = tekst1.get_rect()
    tekstRect1.center = (350, 268)
    ekraan.blit(tekst1, tekstRect1)

    """Liikumise nupp"""
    pygame.draw.rect(ekraan, nupu_varv, Nupp_liikumine, 0)
    tekst2 = font1.render("Liikumine", True, must)
    ekraan.blit(tekst2, (Nupp_liikumine.x + 160, Nupp_liikumine.y + 9))

    """Uste nupp"""
    pygame.draw.rect(ekraan, nupu_varv, Nupp_uksed, 0)
    tekst3 = font1.render("Ukseavad ja küsimused", True, must)
    ekraan.blit(tekst3, (Nupp_uksed.x + 95, Nupp_uksed.y + 9))

    """Mäng nupp"""
    pygame.draw.rect(ekraan, nupu_varv, Nupp_MÄNG, 0)
    tekst4 = font1.render("MÄNG", True, must)
    ekraan.blit(tekst4, (Nupp_MÄNG.x + 18, Nupp_MÄNG.y + 14))

"""Õpetus menüü osad"""
def liikumine_lk1():
    ekraan.fill(tausta_varv)
    pygame.draw.rect(ekraan, kasti_varv, [10, 228, 680, 342], 0)
    
    tekst5 = font1.render('''
            Liikuda saab igas suunas ehk "üles", "alla",
    "paremale" ja "vasakule". Liikumiseks tuleb kirjutada
    soovitud liikumise suund ekraanil olevasse tekstikasti.''', True, must)
    tekstRect5 = tekst5.get_rect()
    tekstRect5.center = (340, 291)
    ekraan.blit(tekst5, tekstRect5)

    pygame.draw.rect(ekraan, nupu_varv, nupp_edasi, 0)
    tekst6 = font0.render("Edasi", True, must)
    ekraan.blit(tekst6, (nupp_edasi.x + 20, nupp_edasi.y + 11))

    pygame.draw.rect(ekraan, nupu_varv, Nupp_TAGASI, 0)
    tekst8 = font1.render("TAGASI", True, must)
    ekraan.blit(tekst8, (Nupp_TAGASI.x + 10, Nupp_TAGASI.y + 13))

def liikumine_lk2():
    ekraan.fill(tausta_varv)
    pygame.draw.rect(ekraan, kasti_varv, [10, 228, 680, 342], 0)
    
    tekst9 = font1.render('''
        Liikuda saad kui kirjutad tekstikasti valitud suuna.
    Näiteks: "vasakule" või "üles". Töötavad ka "vasak" või
            "parem" ja ka iga suuna ingliskeelne vaste.
                        Proovi see üleval tekstikastis läbi.''', True, must)
    tekstRect9 = tekst9.get_rect()
    tekstRect9.center = (340, 291)
    ekraan.blit(tekst9, tekstRect9)

    joonista_tekstikast()

    pygame.draw.rect(ekraan, nupu_varv, nupp_edasi, 0)
    tekst6 = font0.render("Edasi", True, must)
    ekraan.blit(tekst6, (nupp_edasi.x + 20, nupp_edasi.y + 11))

    pygame.draw.rect(ekraan, nupu_varv, nupp_tagasi, 0)
    tekst7 = font0.render("Tagasi", True, must)
    ekraan.blit(tekst7, (nupp_tagasi.x + 15, nupp_tagasi.y + 11))

def liikumine_lk3():
    ekraan.fill(tausta_varv)
    pygame.draw.rect(ekraan, kasti_varv, [10, 228, 680, 342], 0)
    
    tekst10 = font0.render('''
    Tegid õpetuse läbi!''', True, must)
    tekstRect10 = tekst10.get_rect()
    tekstRect10.center = (335, 291)
    ekraan.blit(tekst10, tekstRect10)

    pygame.draw.rect(ekraan, nupu_varv, nupp_tagasi, 0)
    tekst7 = font0.render("Tagasi", True, must)
    ekraan.blit(tekst7, (nupp_tagasi.x + 15, nupp_tagasi.y + 11))

    pygame.draw.rect(ekraan, nupu_varv, Nupp_TAGASI, 0)
    tekst8 = font1.render("TAGASI", True, must)
    ekraan.blit(tekst8, (Nupp_TAGASI.x + 10, Nupp_TAGASI.y + 11))

def uksed_lk1():
    ekraan.fill(tausta_varv)
    pygame.draw.rect(ekraan, kasti_varv, [10, 228, 680, 342], 0)
    
    tekst10 = font1.render('''
    Selleks, et lossis kinnistest ustest läbi pääseda,
    on vaja vastata küsimustele. Kõik küsimused on autor
    J. R. R. Tolkieni raamatute või tema enda kohta.''', True, must)
    tekstRect10 = tekst10.get_rect()
    tekstRect10.center = (335, 291)
    ekraan.blit(tekst10, tekstRect10)

    pygame.draw.rect(ekraan, nupu_varv, nupp_edasi, 0)
    tekst6 = font0.render("Edasi", True, must)
    ekraan.blit(tekst6, (nupp_edasi.x + 20, nupp_edasi.y + 11))

    pygame.draw.rect(ekraan, nupu_varv, Nupp_TAGASI, 0)
    tekst8 = font1.render("TAGASI", True, must)
    ekraan.blit(tekst8, (Nupp_TAGASI.x + 10, Nupp_TAGASI.y + 11))

def uksed_lk2():
    ekraan.fill(tausta_varv)
    pygame.draw.rect(ekraan, kasti_varv, [10, 228, 680, 342], 0)
    
    tekst11 = font1.render('''
    Kinnise ukse ette jõudes, tuleb ette küsimus,
    mis selle ukse juurde kuulub ja valik vastuseid.
    Igal küsimusel on ainult üks õige vastus.
    Pärast õigesti vastamist, avaneb uks.''', True, must)
    tekstRect11 = tekst11.get_rect()
    tekstRect11.center = (335, 291)
    ekraan.blit(tekst11, tekstRect11)
    
    pygame.draw.rect(ekraan, nupu_varv, nupp_edasi, 0)
    tekst6 = font0.render("Edasi", True, must)
    ekraan.blit(tekst6, (nupp_edasi.x + 20, nupp_edasi.y + 11))

    pygame.draw.rect(ekraan, nupu_varv, nupp_tagasi, 0)
    tekst7 = font0.render("Tagasi", True, must)
    ekraan.blit(tekst7, (nupp_tagasi.x + 15, nupp_tagasi.y + 11))

def uksed_lk3():
    ekraan.fill(tausta_varv)
    pygame.draw.rect(ekraan, kasti_varv, [10, 228, 680, 342], 0)
    
    tekst12 = font0.render('''Tegid õpetuse läbi!''', True, must)
    tekstRect12 = tekst12.get_rect()
    tekstRect12.center = (335, 291)
    ekraan.blit(tekst12, tekstRect12)

    pygame.draw.rect(ekraan, nupu_varv, nupp_tagasi, 0)
    tekst7 = font0.render("Tagasi", True, must)
    ekraan.blit(tekst7, (nupp_tagasi.x + 15, nupp_tagasi.y + 11))

    pygame.draw.rect(ekraan, nupu_varv, Nupp_TAGASI, 0)
    tekst8 = font1.render("TAGASI", True, must)
    ekraan.blit(tekst8, (Nupp_TAGASI.x + 10, Nupp_TAGASI.y + 11))
    
def võidu_ekraan():
  while True:
    """sündmused"""
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        sys.exit()

    ekraan.fill((226, 129, 255))

    """suurim ristkülik"""
    pygame.draw.rect(ekraan, [153, 8, 141], [46, 46, 600, 480], 4)
    pygame.draw.rect(ekraan, [198, 40, 185], [42, 42, 600, 480], 4)
    pygame.draw.rect(ekraan, [221, 59, 208], [38, 38, 600, 480], 4)
    pygame.draw.rect(ekraan, [250, 100, 238], [34, 34, 600, 480], 4)

    """tekst"""
    tekst = font.render("Palju õnne, oled võitnud!", True, (111, 4, 144))
    tekst_rect = tekst.get_rect(center=(pikkus // 2, kõrgus // 2))
    ekraan.blit(tekst, tekst_rect)

    pygame.display.update()

def game():
    global user_tekst, active
    praegune_ekraan = "algus"
    praegune_korrus = "Kolmas korrus"
    käsu_tekst = ""
    teade = "Kirjuta käsk ja vajuta Enter"
    
    running = True
    while running:
        dt = kell.tick(60) / 1000.0
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos

                if praegune_ekraan == "algus":
                    if mängi_nupp.collidepoint(pos):
                        praegune_ekraan = "tutorial_menüü"
                    elif lõpeta_nupp.collidepoint(pos):
                        running = False

                elif praegune_ekraan == "tutorial_menüü":
                    if Nupp_liikumine.collidepoint(pos):
                        praegune_ekraan = "liikumine1"
                    elif Nupp_uksed.collidepoint(pos):
                        praegune_ekraan = "uksed1"
                    elif Nupp_MÄNG.collidepoint(pos):
                        praegune_ekraan = "mäng"

                elif praegune_ekraan == "liikumine1":
                    if Nupp_TAGASI.collidepoint(pos):
                        praegune_ekraan = "tutorial_menüü"
                    elif nupp_edasi.collidepoint(pos):
                        praegune_ekraan = "liikumine2"

                elif praegune_ekraan == "liikumine2":
                    active = sisestus.collidepoint(pos)
                    if nupp_edasi.collidepoint(pos):
                        active = False
                        praegune_ekraan = "liikumine3"
                    elif nupp_tagasi.collidepoint(pos):
                        active = False
                        praegune_ekraan = "liikumine1"

                elif praegune_ekraan == "liikumine3":
                    if Nupp_TAGASI.collidepoint(pos):
                        praegune_ekraan = "tutorial_menüü"
                    elif nupp_tagasi.collidepoint(pos):
                        praegune_ekraan = "liikumine2"

                elif praegune_ekraan == "uksed1":
                    if Nupp_TAGASI.collidepoint(pos):
                        praegune_ekraan = "tutorial_menüü"
                    elif nupp_edasi.collidepoint(pos):
                        praegune_ekraan = "uksed2"

                elif praegune_ekraan == "uksed2":
                    active = sisestus.collidepoint(pos)
                    if nupp_edasi.collidepoint(pos):
                        active = False
                        praegune_ekraan = "uksed3"
                    elif nupp_tagasi.collidepoint(pos):
                        active = False
                        praegune_ekraan = "uksed1"

                elif praegune_ekraan == "uksed3":
                    if nupp_tagasi.collidepoint(pos):
                        praegune_ekraan = "uksed2"
                    elif Nupp_TAGASI.collidepoint(pos):
                        praegune_ekraan = "tutorial_menüü"

            elif event.type == pygame.KEYDOWN:
                if praegune_ekraan in ("liikumine2", "uksed2") and active:
                    if event.key == pygame.K_RETURN:
                        active = False
                    elif event.key == pygame.K_BACKSPACE:
                        user_tekst = user_tekst[:-1]
                    elif event.unicode and event.unicode.isprintable():
                        user_tekst += event.unicode

                elif praegune_ekraan == "mäng" and praegune_korrus != "Lõpetatud":
                    if event.key == pygame.K_RETURN:
                        if praegune_korrus == "Kolmas korrus":
                            teade = täida_käsk_3(käsu_tekst)
                        elif praegune_korrus == "Teine korrus":
                            teade = täida_käsk_2(käsu_tekst)
                        elif praegune_korrus == "Esimene korrus":
                            teade = täida_käsk_1(käsu_tekst)
                        käsu_tekst = ""
                    elif event.key == pygame.K_BACKSPACE:
                        käsu_tekst = käsu_tekst[:-1]
                    elif event.unicode and event.unicode.isprintable():
                        käsu_tekst += event.unicode

        if praegune_ekraan == "algus":
            algus_ekraan()
        elif praegune_ekraan == "tutorial_menüü":
            tutorial_menüü()
        elif praegune_ekraan == "liikumine1":
            liikumine_lk1()
        elif praegune_ekraan == "liikumine2":
            liikumine_lk2()
        elif praegune_ekraan == "liikumine3":
            liikumine_lk3()
        elif praegune_ekraan == "uksed1":
            uksed_lk1()
        elif praegune_ekraan == "uksed2":
            uksed_lk2()
        elif praegune_ekraan == "uksed3":
            uksed_lk3()
        elif praegune_ekraan == "mäng":
            if praegune_korrus == "Kolmas korrus":
                aktiivne_tegelane = tegelane_3
                aktiivne_tegelane.uuenda(dt, kivid_3 + esemed_3)
                for indeks, ala in enumerate(küsimuste_alad_3):
                    if not lahendatud_küsimused_3[indeks] and aktiivne_tegelane.rect.colliderect(ala):
                        käsu_tekst = ""
                        if ava_quiz3(ekraan, küsimuse_id=indeks):
                            lahendatud_küsimused_3[indeks] = True
                            teade = "Küsimus õigesti vastatud! Jätka teekonda."
                sein_3()
                for indeks, ala in enumerate(küsimuste_alad_3):
                    if not lahendatud_küsimused_3[indeks]:
                        pygame.draw.rect(ekraan, (65, 40, 14), ala)
                aktiivne_tegelane.joonista(ekraan)

            elif praegune_korrus == "Teine korrus":
                aktiivne_tegelane = tegelane_2
                aktiivne_tegelane.uuenda(dt, kivid_2 + esemed_2)
                for indeks, ala in enumerate(küsimuste_alad_2):
                    if not lahendatud_küsimused_2[indeks] and aktiivne_tegelane.rect.colliderect(ala):
                        käsu_tekst = ""
                        if ava_quiz2(ekraan, küsimuse_id=indeks):
                            lahendatud_küsimused_2[indeks] = True
                            teade = "Küsimus õigesti vastatud! Jätka teekonda."
                sein_2()
                for indeks, ala in enumerate(küsimuste_alad_2):
                    if not lahendatud_küsimused_2[indeks]:
                        pygame.draw.rect(ekraan, (65, 40, 14), ala)
                aktiivne_tegelane.joonista(ekraan)

            elif praegune_korrus == "Esimene korrus":
                aktiivne_tegelane = tegelane_1
                aktiivne_tegelane.uuenda(dt, kivid_1 + esemed_1)
                for indeks, ala in enumerate(küsimuste_alad_1):
                    if not lahendatud_küsimused_1[indeks] and aktiivne_tegelane.rect.colliderect(ala):
                        käsu_tekst = ""
                        if ava_quiz1(ekraan, küsimuse_id=indeks):
                            lahendatud_küsimused_1[indeks] = True
                            teade = "Küsimus õigesti vastatud! Jätka teekonda."
                sein_1()
                for indeks, ala in enumerate(küsimuste_alad_1):
                    if not lahendatud_küsimused_1[indeks]:
                        pygame.draw.rect(ekraan, (65, 40, 14), ala)
                aktiivne_tegelane.joonista(ekraan)

            else:
                aktiivne_tegelane = None
                võidu_ekraan()

            if aktiivne_tegelane is not None:
                praegune_korrus, uus_teade = korruste_vahetus(praegune_korrus, aktiivne_tegelane)
                if uus_teade:
                    teade = uus_teade

            joonista_käsuriba(käsu_tekst, teade)
                
        pygame.display.update()
    
    pygame.quit()
    sys.exit()

"""välja kutsumine"""
if __name__ == "__main__":
    game()
