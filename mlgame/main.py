# ТАКСІ — гра на Pygame (керує людина стрілками на клавіатурі)
# Мета: забрати пасажира та довезти його до парковки готелю.


import pygame as pg
import random

# ==================================================
# 1. КОНСТАНТИ ГРИ
# ==================================================

FPS = 60
WIDTH, HEIGHT = 700, 450
START_POS = (320, 300)
PLAYER_SPEED = 5

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# ==================================================
# 2. ІНІЦІАЛІЗАЦІЯ PYGAME
# ==================================================

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))

clock = pg.time.Clock()

# ==================================================
# 3. ЗАВАНТАЖЕННЯ ЗОБРАЖЕНЬ
# ==================================================

#taxi
images = {
    'bg': pg.image.load('img/Background.png').convert(),
    'player': {
        'rear': pg.image.load('img/cab_rear.png').convert_alpha(),
        'front': pg.image.load('img/cab_front.png').convert_alpha(),
        'left': pg.image.load('img/cab_left.png').convert_alpha(),
        'right': pg.image.load('img/cab_right.png').convert_alpha(),
    }
}

player_view = 'rear'
player_react = images['player']['rear'].get_rect(topleft=START_POS)

def draw_game():
    screen.blit(images['bg'], dest(0, 0))
    screen.blit(images['player'][player_view], player_react)
    pg.display.flip()


# ==================================================
# 8. ГОЛОВНИЙ ЦИКЛ ГРИ: події → клавіші → рух → перевірки → малювання
# ==================================================

run = True
while run:
    clock.tick(FPS)
    for event in pg.event.get():
        if event.type == pg.QUIT:
            run = False

    keys = pg.key.get_pressed()
    dx, dy = 0, 0
    if keys[pg.K_RIGHT]:
        dx = 1
        player_view = 'right'
    elif keys[pg.K_LEFT]:
        dx = -1
        player_view = 'left'

    player_react.x +- PLAYER_SPEED * dx

    draw_game()

pg.quit()