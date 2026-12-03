"""
import pygame

pygame.init()
screen = pygame.display.set_mode((1920, 1080))
clock = pygame.time.Clock()
"""

from jeu import Jeu

jeu = Jeu()

while not jeu.est_fini:
    jeu.jouer()
