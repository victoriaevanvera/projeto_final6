import pygame

#lugares/plataformas
plataformas = [
    [ 200, 400, 100, 20],
    [ 400, 300, 100, 20],
    [ 150, 200, 100, 20],
]
#criando as plataformas
def colocar_plataformas(tela):
    for plataforma in plataformas:
        pygame.draw.rect(tela, (50, 10, 200), plataforma)