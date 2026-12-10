import pygame
import sys
import time
import random

pygame.init()
clock = pygame.time.Clock()

pikkus, kõrgus = 700, 550
ekraan = pygame.display.set_mode((pikkus, kõrgus))
pygame.display.set_caption("Küsimus")

tume= (182, 7, 168)
hele = (211, 101, 245)
must = (0, 0, 0)
valge = (255, 255, 255)

font1 = pygame.font.SysFont('timesnewroman', 35)
font2 = pygame.font.SysFont('timesnewroman', 25)

nupp_vastus1 = pygame.Rect(135, 150, 430, 40)
nupp_vastus2 = pygame.Rect(135, 200, 430, 40)
nupp_vastus3 = pygame.Rect(135, 250, 430, 40)
nupp_vastus4 = pygame.Rect(135, 300, 430, 40)

küsimused = [
    ["Küsimus?", ["vastus1", "vastus2", "vastus3", "vastus4"]]
]

def joonista_küsimus1():
    küsimus = küsimused[0][0]
    tekst1 = font1.render(küsimus, True, valge)
    tekstRect1 = tekst1.get_rect()
    tekstRect1.center = (350, 100)
    ekraan.blit(tekst1, tekstRect1)

def joonista_nupp1():
    hiir = pygame.mouse.get_pos()
    pygame.draw.rect(ekraan, (250, 250, 250), nupp_vastus1, 0)
    pygame.draw.rect(ekraan, tume if nupp_vastus1.collidepoint(hiir) else valge, nupp_vastus1)
    vastus1 = küsimused[0][1][0]
    tekst2 = font2.render(vastus1, True, must)
    ekraan.blit(tekst2, (nupp_vastus1.x + 175, nupp_vastus1.y + 8))

def joonista_nupp2():
    hiir = pygame.mouse.get_pos()
    pygame.draw.rect(ekraan, (250, 250, 250), nupp_vastus2, 0)
    pygame.draw.rect(ekraan, tume if nupp_vastus2.collidepoint(hiir) else valge, nupp_vastus2)
    vastus2 = küsimused[0][1][1]
    tekst3 = font2.render(vastus2, True, must)
    ekraan.blit(tekst3, (nupp_vastus2.x + 175, nupp_vastus2.y + 8))

def joonista_nupp3():
    hiir = pygame.mouse.get_pos()
    pygame.draw.rect(ekraan, (250, 250, 250), nupp_vastus3, 0)
    pygame.draw.rect(ekraan, tume if nupp_vastus3.collidepoint(hiir) else valge, nupp_vastus3)
    vastus3 = küsimused[0][1][2]
    tekst4 = font2.render(vastus3, True, must)
    ekraan.blit(tekst4, (nupp_vastus3.x + 175, nupp_vastus3.y + 8))

def joonista_nupp4():
    hiir = pygame.mouse.get_pos()
    pygame.draw.rect(ekraan, (250, 250, 250), nupp_vastus4, 0)
    pygame.draw.rect(ekraan, tume if nupp_vastus4.collidepoint(hiir) else valge, nupp_vastus4)
    vastus4 = küsimused[0][1][3]
    tekst5 = font2.render(vastus4, True, must)
    ekraan.blit(tekst5, (nupp_vastus4.x + 175, nupp_vastus4.y + 8))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
                    
        if event.type == pygame.MOUSEBUTTONDOWN:
            if nupp_vastus1.collidepoint(event.pos):
                ekraan.fill(hele)
                joonista_küsimus1()
                joonista_nupp1()

                tekst_õige = font1.render("ÕIGE!", True, valge)
                ekraan.blit(tekst_õige, (300, 350))
                pygame.display.flip()

                pygame.event.pump()
                time.sleep(2)
            
                pygame.quit()
                sys.exit()
                
            elif nupp_vastus2.collidepoint(event.pos) or nupp_vastus3.collidepoint(event.pos) or nupp_vastus4.collidepoint(event.pos):
                tekst_vale = "VALE, proovi uuesti!"
                tekst_teade = font1.render(tekst_vale, True, valge)
                ekraan.blit(tekst_teade, (200, 350))
                pygame.display.flip()
                time.sleep(1)
                
        ekraan.fill(hele)
        joonista_küsimus1()
        joonista_nupp1()
        joonista_nupp2()
        joonista_nupp3()
        joonista_nupp4()
        pygame.display.flip()
        
