
import pygame
import sys

"""ekraani loomine"""
pygame.init()
pikkus, kõrgus = 700, 570
ekraan = pygame.display.set_mode((pikkus, kõrgus))
pygame.display.set_caption("Teksti põhine fantaasiamäng")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 26)

"""konstandid"""
kivi_laius, kivi_kõrgus = 25, 19
liikumise_kiirus = 160.0  # pikslit sekundis

"""pildid"""
tegelase_pilt = pygame.image.load("tile008.png")
tegelase_pilt = pygame.transform.scale(tegelase_pilt, (28, 28))

kivi_pilt = pygame.image.load("tile.tile.png")
kivi_pilt = pygame.transform.scale(kivi_pilt, (kivi_laius, kivi_kõrgus))


class Kivi:
    def __init__(self, x, y, pilt2):
        self.pilt2 = pilt2
        self.rect = pygame.Rect(0, 0, kivi_laius, kivi_kõrgus)
        self.rect.topleft = (x, y)

    def joonista(self, ekraan):
        ekraan.blit(self.pilt2, self.rect)

def lisa_rida(kivid, x, y, arv, pilt):
    for i in range(arv):
        kivid.append(Kivi(x + i * kivi_laius, y, pilt))


def lisa_veerg(kivid, x, y, arv, pilt):
    for i in range(arv):
        kivid.append(Kivi(x, y + i * kivi_kõrgus, pilt))


def loo_labürint(pikkus, kõrgus, pilt):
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
    # lisa_rida(kivid, x=25, y=285, arv=3, pilt=pilt)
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

kivid = loo_labürint(pikkus, kõrgus, kivi_pilt)

def sein():
    ekraan.fill((72, 71, 72))
    for kivi in kivid:
        kivi.joonista(ekraan)


""" Liikumine """
class Tegelane:
    def __init__(self, x, y, pilt):
        self.pilt = pilt
        self.rect = pygame.Rect(0, 0, 28, 28)
        self.rect.center = (x, y)
        self.alg_x = float(self.rect.x)
        self.alg_y = float(self.rect.y)
        self.siht_x = float(self.rect.x)
        self.siht_y = float(self.rect.y)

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
        
tegelane = Tegelane(660, 536, tegelase_pilt)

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

    dx, dy = 0.0, 0.0
    if suund in ("left", "vasakule", "vasak"):
        dx = -5*vahemaa
    elif suund in ("right", "paremale", "parem"):
        dx = 2*vahemaa
    elif suund in ("up", "üles", "ules"):
        dy = -vahemaa
    elif suund in ("down", "alla"):
        dy = vahemaa
    else:
        return f"Tundmatu suund: {suund}"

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

def game():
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
                    teade = täida_käsk(käsu_tekst)
                    käsu_tekst = ""
                elif event.key == pygame.K_BACKSPACE:
                    käsu_tekst = käsu_tekst[:-1]
                elif event.unicode and event.unicode.isprintable():
                    käsu_tekst += event.unicode

        tegelane.uuenda(dt, kivid)

        """taust ja tegelase joonistamine"""
        sein()
        tegelane.joonista(ekraan)
        joonista_käsuriba(käsu_tekst, teade)
        pygame.display.update()

    pygame.quit()
    sys.exit()


"""välja kutsumine"""
game()

