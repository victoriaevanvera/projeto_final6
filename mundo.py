import pygame

class Mundo:
    def __init__(self, dados, lado_grade):
        self.bloco_list = []
        
        #Imagens
        tijolo_img = pygame.image.load('img/tijolo.jpeg')

        #Tijolo (para outros elementos graficos, basta copiar e editar o elemento)
        linha_contagem = 0
        for linha in dados:
            coluna_contagem = 0
            for bloco in linha:
                if bloco == 0:
                    img = pygame.transform.scale(tijolo_img, (lado_grade, lado_grade))
                    img_rect = img.get_rect()
                    img_rect.x = coluna_contagem * lado_grade
                    img_rect.y = linha_contagem * lado_grade
                    self.bloco_list.append((img, img_rect))
                coluna_contagem += 1
            linha_contagem += 1

    def desenho(self, janela):
        for bloco in self.bloco_list:
            janela.blit(bloco[0], bloco[1])
