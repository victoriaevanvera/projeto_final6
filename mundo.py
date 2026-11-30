import os
import pygame

class Mundo:
    def __init__(self, dados, lado_grade):
        self.bloco_list = []
        
        #Imagens
        base_dir = os.path.dirname(os.path.abspath(__file__))
        tijolo_img = pygame.image.load(os.path.join(base_dir, 'img/tijolo.jpeg')).convert()

        
        linha_contagem = 0
        for linha in dados:
            coluna_contagem = 0
            for bloco in linha:
                #Tijolo = 1 (para outros elementos graficos, basta copiar e editar o elemento)
                if bloco == 1:
                    img = pygame.transform.scale(tijolo_img, (lado_grade, lado_grade))
                    img_rect = img.get_rect()
                    img_rect.x = coluna_contagem * lado_grade
                    img_rect.y = linha_contagem * lado_grade
                    self.bloco_list.append((img, img_rect))
                    
        #Avançam os contadores para o proximo quadrado
                coluna_contagem += 1
            linha_contagem += 1

    def desenho(self, janela, camera_x=0):
        for bloco in self.bloco_list:
            janela.blit(bloco[0], (bloco[1].x - camera_x, bloco[1].y))