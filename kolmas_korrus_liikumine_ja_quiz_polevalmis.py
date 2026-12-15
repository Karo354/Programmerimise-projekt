import pygame
import sys
import time

"""ekraani loomine"""
pygame.init()
pikkus, kõrgus = 700, 570
ekraan = pygame.display.set_mode((pikkus, kõrgus))
pygame.display.set_caption("Teksti põhine fantaasiamäng")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 26)
font1 = pygame.font.SysFont('timesnewroman', 35)
font2 = pygame.font.SysFont('timesnewroman', 25)

"""küsimustiku värvid"""
tume= (182, 7, 168)
hele = (211, 101, 245)
must = (0, 0, 0)
valge = (255, 255, 255)


"""konstandid"""
kivi_laius, kivi_kõrgus = 25, 19
liikumise_kiirus = 160.0  # pikslit sekundis

"""uus"""
kapp_laius, kapp_kõrgus = 16, 13
kast_laius, kast_kõrgus = 20, 14
pink_laius, pink_kõrgus = 25, 14
post_laius, post_kõrgus = 20, 30


"""pildid"""
tegelase_pilt_vasak = pygame.image.load("tile008.png")
tegelase_pilt_vasak = pygame.transform.scale(tegelase_pilt_vasak, (28, 28))

tegelase_pilt_parem = pygame.image.load("tile004.png")
tegelase_pilt_parem = pygame.transform.scale(tegelase_pilt_parem, (28, 28))

kivi_pilt = pygame.image.load("tile.tile.png")
kivi_pilt = pygame.transform.scale(kivi_pilt, (kivi_laius, kivi_kõrgus))

"""uus"""
kapp_pilt = pygame.image.load("kapp.png")
kapp_pilt = pygame.transform.scale(kapp_pilt, (kapp_laius, kapp_kõrgus))

kast_pilt = pygame.image.load("Kast (2).png")
kast_pilt = pygame.transform.scale(kast_pilt, (kast_laius, kast_kõrgus))

pink_pilt = pygame.image.load("tool.png")
pink_pilt = pygame.transform.scale(pink_pilt, (pink_laius, pink_kõrgus))

post_pilt = pygame.image.load("post.png")
post_pilt = pygame.transform.scale(post_pilt, (post_laius, post_kõrgus))

"""uus"""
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
    def __init__(self, x, y, pilt_vasak, pilt_parem):
        self.pilt_vasak = pilt_vasak
        self.pilt_parem = pilt_parem
        self.pilt = pilt_vasak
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
        pygame.draw.rect(ekraan, (255, 0, 0), self.rect, 1)


tegelane = Tegelane(660, 536, tegelase_pilt_vasak, tegelase_pilt_parem)

"""uus"""

"""kapid"""
kapp = Kapp(175, 456, kapp_pilt)
kapp2 = Kapp(525, 190, kapp_pilt)
kapp3 = Kapp(660, 380, kapp_pilt)
kapp4 = Kapp(645, 380, kapp_pilt)
kapp5 = Kapp(630, 380, kapp_pilt)
kapp6 = Kapp(190, 456, kapp_pilt)
kapp7 = Kapp(335, 380, kapp_pilt)
kapp8 = Kapp(475, 329, kapp_pilt)
kapp9 = Kapp(25, 247, kapp_pilt)
kapp10 = Kapp(535, 28, kapp_pilt)
"""kastid"""
kast = Kast(655, 465, kast_pilt)
kast2 = Kast(635, 456, kast_pilt)
kast3 = Kast(275, 19, kast_pilt)
kast4 = Kast(655, 114, kast_pilt)
kast5 = Kast(380, 133, kast_pilt)
kast6 = Kast(360, 133, kast_pilt)
kast7 = Kast(25, 304, kast_pilt)
kast8 = Kast(200, 266, kast_pilt)
kast9 = Kast(430, 295, kast_pilt)
kast10 = Kast(380, 462, kast_pilt)
"""pingid"""
pink = Pink(25, 456, pink_pilt)
pink2 = Pink(200, 19, pink_pilt)
pink3 = Pink(225, 19, pink_pilt)
pink4 = Pink(420, 456, pink_pilt)
"""postid"""
post = Post(655, 178, post_pilt)
post2 = Post(655, 447, post_pilt)
post3 = Post(225, 125, post_pilt)
post4 = Post(25, 370, post_pilt)
post5 = Post(525, 10, post_pilt)
post6 = Post(430, 275, post_pilt)
post7 = Post(25, 9, post_pilt)
post8 = Post(400, 446, post_pilt)

esemed = [
    kapp, kapp2, kapp3, kapp4, kapp5, kapp6, kapp7, kapp8, kapp9, kapp10,
    kast, kast2, kast3, kast4, kast5, kast6, kast7, kast8, kast9, kast10,
    pink, pink2, pink3, pink4,
    post, post2, post3, post4, post5, post6, post7, post8,
]


def lisa_rida(kivid, x, y, arv, pilt):
    for i in range(arv):
        kivid.append(Kivi(x + i * kivi_laius, y, pilt))

def lisa_veerg(kivid, x, y, arv, pilt):
    for i in range(arv):
        kivid.append(Kivi(x, y + i * kivi_kõrgus, pilt))


"""uus"""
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


"""uus"""

kivid = loo_korrus_kolm(pikkus, kõrgus, kivi_pilt)


"""uus"""

def sein_3():
    ekraan.fill((72, 71, 72))
    for kivi in kivid:
        kivi.joonista(ekraan)

    """postid"""
    post.joonista(ekraan)
    post2.joonista(ekraan)
    post3.joonista(ekraan)
    post4.joonista(ekraan)
    post5.joonista(ekraan)
    post6.joonista(ekraan)
    post7.joonista(ekraan)
    post8.joonista(ekraan)
    """kapid"""
    kapp.joonista(ekraan)
    kapp2.joonista(ekraan)
    kapp3.joonista(ekraan)
    kapp4.joonista(ekraan)
    kapp5.joonista(ekraan)
    kapp6.joonista(ekraan)
    kapp7.joonista(ekraan)
    kapp8.joonista(ekraan)
    kapp9.joonista(ekraan)
    kapp10.joonista(ekraan)
    """kastid"""
    kast.joonista(ekraan)
    kast2.joonista(ekraan)
    kast3.joonista(ekraan)
    kast4.joonista(ekraan)
    kast5.joonista(ekraan)
    kast6.joonista(ekraan)
    kast7.joonista(ekraan)
    kast8.joonista(ekraan)
    kast9.joonista(ekraan)
    kast10.joonista(ekraan)
    """pingid"""
    pink.joonista(ekraan)
    pink2.joonista(ekraan)
    pink3.joonista(ekraan)
    pink4.joonista(ekraan)
    """ukeavad"""
    pygame.draw.rect(ekraan, (72, 71, 72),(675, 38, 25, 38), 0)
    
def täida_käsk(käsk):
    osad = käsk.strip().lower().split()
    if not osad:
        return "Tühi käsk."

    if osad[0] in ("go", "move", "mine", "liigu", "astu"):
        osad = osad[1:]

    if not osad:
        return "Sisesta suund (vasakule, paremale, üles, alla, left, right, up, down)."

    suund = osad[0]
    vahemaa = 40.0
    if len(osad) > 1:
        try:
            vahemaa = float(osad[1])
        except ValueError:
            return f"Vigane kaugus: {osad[1]}"
        
    tx, ty = tegelane.rect.centerx, tegelane.rect.centery    
    dx, dy = 0.0, 0.0
    #if praegune_korrus == 'Kolmas korrus':
    if suund in ("left", "vasakule", "vasak", "a"):
        #IX
        if 200 <= tx <= 500 and 0 <= ty <= 100:
            dx = -2*vahemaa
        #IX,5
        elif 100 <= tx <= 200 and 0 <= ty <= 150:
            dx = -2*vahemaa
        #VII
        elif 0 < tx <= 200 and 150 <= ty <= 300:
            dx = -2*vahemaa
        #III
        elif 0 <= tx <= 350 and 375 <= ty <= 450:
            dx = -0.5*vahemaa
        #IV,5
        elif 25 <= tx <= 200 and 300 <= ty <= 350:
            dx = -2*vahemaa
        #X
        elif 400 <= tx <= 700 and 100 <= ty <= 150:
            dx = -1.5*vahemaa
        #VI
        elif 200 <= tx <= 400 and 100 <= ty <= 250:
            dx = -2*vahemaa
        #
        #elif 400 <= tx <= 700 and 300 <= ty <= 350:
            #dx = -2*vahemaa
        #I
        elif 200 <= tx <= 550 and 450 <= ty <= 600:
            dx = -5*vahemaa
        #IV
        elif 200 <= tx <= 700 and 250 <= ty <= 350:
            dx = -2*vahemaa
        #V
        elif 350 <= tx <= 700 and 350 <= ty <= 450:
            dx = -2*vahemaa
        else:
            dx = -vahemaa
    elif suund in ("right", "paremale", "parem", "d"):
        #IX
        if 200 <= tx <= 500 and 0 < ty < 100:
            dx = 2*vahemaa
        #IX,5
        elif 100 <= 200 and 0 < ty < 150:
            dx = 2*vahemaa
        #VII
        elif 0 < tx <= 200 and 150 <= ty <= 300:
            dx = 2*vahemaa
        #III
        elif 0 <= tx <= 350 and 375 <= ty <= 450:
            dx = 0.5*vahemaa
        #IV,5
        elif 25 <= tx <= 200 and 300 <= ty <= 350:
            dx = 2*vahemaa
        #X
        elif 400 <= tx <= 700 and 100 <= ty <= 150:
            dx = 1.5*vahemaa
        #VI
        elif 200 <= tx <= 400 and 100 <= ty <= 250:
            dx = 2*vahemaa
        #
        #elif 400 <= tx <= 700 and 300 <= ty <= 350:
            #dx = 2*vahemaa
        #I
        elif 200 <= tx <= 550 and 450 <= ty <= 600:
            dx = 5*vahemaa
        #IV
        elif 200 <= tx <= 700 and 250 <= ty <= 350:
            dx = 2*vahemaa
        #V
        elif 350 <= tx <= 700 and 350 <= ty <= 450:
            dx = 2*vahemaa
        else:
            dx = vahemaa
    elif suund in ("up", "üles", "ules", "w"):
        #VIII
        if 0 < tx <= 100 and 0 < ty <= 150:
            dy = -2*vahemaa
        #X,5
        elif 500 <= tx <= 700 and 0 <= ty <= 100:
            dy = -0.3*vahemaa
        #VII
#         elif 0 < tx <= 200 and 150 <= ty <= 300:
#             dy = -2*vahemaa
        #IV
        elif 200 <= tx <= 700 and 250 <= ty <= 350:
            dy = -2*vahemaa
        #V
        elif 350 <= tx <= 700 and 350 <= ty <= 450:
            dy = -2*vahemaa
        else:
            dy = -vahemaa
    elif suund in ("down", "alla", "s"):
        #VIII
        if 0 < tx < 100 and 0 < ty < 150:
            dy = 2*vahemaa
        #X,5
        elif 500 <= tx <= 700 and 0 <= ty <= 100:
            dy = 0.3*vahemaa
        #VII
#         elif 0 < tx <= 200 and 150 <= ty <= 300:
#             dy = 2*vahemaa
        #IV
        elif 200 <= tx <= 700 and 250 <= ty <= 350:
            dy = 2*vahemaa
        #V
        elif 350 <= tx <= 700 and 350 <= ty <= 450:
            dy = 2*vahemaa
        else:
            dy = vahemaa
    else:
        return f"Tundmatu suund: {suund}"
    
    if suund in ("vasak", "vasakule", "left"):
        tegelane.määra_vaade(suund)
    elif suund in ("parem", "paremale", "right"):
        tegelane.määra_vaade(suund)
    
    tegelane.sea_siht(dx, dy)
    return f"Liigun: {suund}"

def joonista_käsuriba(käsu_tekst, teade):
    # Ülemine poolläbipaistev teateriba (alfa 140 / 255)
    ülemine_riba = pygame.Surface((pikkus, 28), pygame.SRCALPHA)
    ülemine_riba.fill((30, 30, 36, 140))
    ekraan.blit(ülemine_riba, (0, 0))

    teate_riba = font.render(teade, True, (220, 225, 235))
    ekraan.blit(teate_riba, (10, 5))

    # Alumine poolläbipaistev käsuriba (alfa 160 / 255)
    alumine_riba = pygame.Surface((pikkus, 34), pygame.SRCALPHA)
    alumine_riba.fill((30, 30, 36, 160))
    ekraan.blit(alumine_riba, (0, kõrgus - 34))

    käsu_riba = font.render(f"> {käsu_tekst}_", True, (255, 240, 150))
    ekraan.blit(käsu_riba, (10, kõrgus - 26))
    
"""Küsimuste pop-up asukohad"""
küsimuste_alad = [pygame.Rect(100, 440, 50, 15),
                  pygame.Rect(550, 285, 15, 38),
                  pygame.Rect(550, 98, 50, 15)
                  ]

küsimused = [
    ["Kellena töötas J.R.R. Tolkien?", ["Inglise keele õpetaja", "Keemik", "Füüsika õpetaja", "Koristajana"], 0],
    ["Mis on teoses 'Kääbik' oleva draakoni nimi?", ["Frodo", "Elrond", "Smaug", "Gandalf"], 2],
    ["Mitu liiget oli Sõrmuste vennaskonnas?", ["3", "9", "6", "8"], 1]
]

lahendatud_küsimused = [False] * len(küsimused)

"""Valikvastuste nupud"""
vastuste_nupud = [
    pygame.Rect(135, 150, 430, 40),
    pygame.Rect(135, 200, 430, 40),
    pygame.Rect(135, 250, 430, 40),
    pygame.Rect(135, 300, 430, 40)
]

def ava_quiz(ekraan, küsimuse_id=0):
    küsimuse_tekst =  küsimused[küsimuse_id][0]
    valikud = küsimused[küsimuse_id][1]
    õige_indeks = küsimused[küsimuse_id][2]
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
                            joonista_küsimustiku_vaade(ekraan, küsimuse_tekst, valikud, hiir, tagasiside)
                            pygame.display.flip()
                            pygame.event.pump()
                            time.sleep(1.2)
                            return True
                        else:
                            tagasiside = "VALE, proovi uuesti!"
                            joonista_küsimustiku_vaade(ekraan, küsimuse_tekst, valikud, hiir, tagasiside)
                            pygame.display.flip()
                            pygame.event.pump()
                            time.sleep(1)
                            tagasiside = ""

        joonista_küsimustiku_vaade(ekraan, küsimuse_tekst, valikud, hiir, õige_või_vale)
        pygame.display.flip()


def joonista_küsimustiku_vaade(ekraan, küsimuse_tekst, valikud, hiir, tagasiside):
    ekraan.fill(hele)

    tekst1 = font1.render(küsimuse_tekst, True, valge)
    tekstRect1 = tekst1.get_rect(center=(pikkus // 2, 100))
    ekraan.blit(tekst1, tekstRect1)

    for i, nupp in enumerate(vastuste_nupud):
        pygame.draw.rect(ekraan, tume if nupp.collidepoint(hiir) else valge, nupp)
        valiku_pind = font2.render(valikud[i], True, must)
        valiku_rect = valiku_pind.get_rect(center=nupp.center)
        ekraan.blit(valiku_pind, valiku_rect)

    if tagasiside:
        teate_pind = font1.render(tagasiside, True, valge)
        teate_rect = teate_pind.get_rect(center=(pikkus // 2, 370))
        ekraan.blit(teate_pind, teate_rect)


def game():
    global küsimus_lahendatud
    praegune_korrus = "Kolmas korrus"
    käsu_tekst = ""
    teade = "Kirjuta käsk ja vajuta Enter (nt 'liigu vasakule' või 'vasakule')"
    running = True
    
    while running:
        dt = clock.tick(60) / 1000.0
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if praegune_korrus == "Kolmas korrus":
                        teade = täida_käsk(käsu_tekst)
                        käsu_tekst = ""
                        
                elif event.key == pygame.K_BACKSPACE:
                    käsu_tekst = käsu_tekst[:-1]
                elif event.unicode and event.unicode.isprintable():
                    käsu_tekst += event.unicode

        tegelane.uuenda(dt, kivid + esemed)
        
        for indeks, ala in enumerate(küsimuste_alad):
            if not lahendatud_küsimused[indeks] and tegelane.rect.colliderect(ala):
                käsu_tekst = ""
                if ava_quiz(ekraan, küsimuse_id=indeks):
                    lahendatud_küsimused[indeks] = True
                    teade = "Küsimus õigesti vastatud! Jätka teekonda."
            
        """taust ja tegelase joonistamine"""

        """uus"""
        sein_3()
        for indeks, ala in enumerate(küsimuste_alad):
            if not lahendatud_küsimused[indeks]:
                pygame.draw.rect(ekraan, (65, 40, 14), ala)
        tegelane.joonista(ekraan)
        joonista_käsuriba(käsu_tekst, teade)
        pygame.display.update()
    
    pygame.quit()
    sys.exit()

"""välja kutsumine"""
game()

