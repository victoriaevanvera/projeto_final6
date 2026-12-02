import os
import pygame

class Coletavel:
    def __init__(self, x, y):
        #posição do coletável crachá
        self.x = x
        self.y = y
        #imagem do crachá
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.image = pygame.image.load(os.path.join(base_dir, 'img/coletavel_cracha.png')).convert_alpha()
        #Transformando em retângulo e criando variável pra checagem
        self.rect = self.image.get_rect(topleft=(self.x, self.y))
        self.coletado = False

    def draw(self, janela, camera_x=0):
        janela.blit(self.image, (self.x - camera_x, self.y))
