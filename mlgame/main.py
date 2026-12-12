import pygame as pg
import random

FPS = 60
WIDTH, HEIGHT = 700, 450

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))

clock = pg.time.Clock()

run = True
while run:
    clock.tick(FPS)