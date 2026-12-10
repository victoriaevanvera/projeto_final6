import os
import pygame

def adicionar_contorno(imagem, cor=(255, 255, 255), espessura=2):
    mascara = pygame.mask.from_surface(imagem)
    contorno_surf = mascara.to_surface(setcolor=cor, unsetcolor=(0, 0, 0, 0))
    
    w, h = imagem.get_size()
    nova_imagem = pygame.Surface((w + espessura * 2, h + espessura * 2), pygame.SRCALPHA)
    
    # Desenha a silhueta branca 
    for dx in range(-espessura, espessura + 1):
        for dy in range(-espessura, espessura + 1):
            if dx != 0 or dy != 0:
                nova_imagem.blit(contorno_surf, (espessura + dx, espessura + dy))
                
    # Desenha a imagem original do crachá por cima no centro
    nova_imagem.blit(imagem, (espessura, espessura))
    return nova_imagem

class Mundo:
    def __init__(self, dados, lado_grade):
        self.bloco_list = []   # Blocos sólidos (colisão)
        # Coletáveis (sem colisão física)
        self.cracha_list = []  
        self.caneta_list = []
        self.energetico_list = []
        self.caipi_list = []
        self.hamburguer_list = []  
        self.cafe_list = []
        
        #Imagens
        base_dir = os.path.dirname(os.path.abspath(__file__))
        tijolo_img = pygame.image.load(os.path.join(base_dir, 'img/tijolo.jpeg')).convert()
        cracha_img = pygame.image.load(os.path.join(base_dir, 'img/coletavel_cracha.png')).convert_alpha()
        caneta_img = pygame.image.load(os.path.join(base_dir, 'img/coletavel_caneta.png')).convert_alpha()
        energetico_img = pygame.image.load(os.path.join(base_dir, 'img/coletavel_energetico.png')).convert_alpha()
        caipi_img = pygame.image.load(os.path.join(base_dir, 'img/coletavel_caipi.png')).convert_alpha()
        hamburguer_img = pygame.image.load(os.path.join(base_dir, 'img/coletavel_hamburguer.png')).convert_alpha()
        cafe_img = pygame.image.load(os.path.join(base_dir, 'img/coletavel_cafe.png')).convert_alpha()
        
        # Redimensiona e aplica o contorno branco nos coletáveis
        cracha_img = pygame.transform.scale(cracha_img, (lado_grade, lado_grade))
        cracha_img = adicionar_contorno(cracha_img, cor=(255, 255, 255), espessura=2)
        caneta_img = pygame.transform.scale(caneta_img, (lado_grade, lado_grade))
        caneta_img = adicionar_contorno(caneta_img, cor=(255, 255, 255), espessura=2)
        energetico_img = pygame.transform.scale(energetico_img, (lado_grade, lado_grade)) 
        energetico_img = adicionar_contorno(energetico_img, cor=(255, 255, 255), espessura=2)
        caipi_img = pygame.transform.scale(caipi_img, (lado_grade, lado_grade))
        caipi_img = adicionar_contorno(caipi_img, cor=(255, 255, 255), espessura=2)
        hamburguer_img = pygame.transform.scale(hamburguer_img, (lado_grade, lado_grade))
        hamburguer_img = adicionar_contorno(hamburguer_img, cor=(255, 255, 255), espessura=2)
        cafe_img = pygame.transform.scale(cafe_img, (lado_grade, lado_grade))
        cafe_img = adicionar_contorno(cafe_img, cor=(255, 255, 255), espessura=2)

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
                #Crachá
                elif bloco == 2:
                    img_cracha = pygame.transform.scale(cracha_img, (lado_grade, lado_grade))
                    img_cracha_rect = img_cracha.get_rect()
                    img_cracha_rect.x = coluna_contagem * lado_grade -2
                    img_cracha_rect.y = linha_contagem * lado_grade -2
                    self.cracha_list.append((img_cracha, img_cracha_rect))
                #Caneta
                elif bloco == 3:
                    img_caneta = pygame.transform.scale(caneta_img, (lado_grade, lado_grade))
                    img_caneta_rect = img_caneta.get_rect()
                    img_caneta_rect.x = coluna_contagem * lado_grade -2
                    img_caneta_rect.y = linha_contagem * lado_grade -2
                    self.caneta_list.append((img_caneta, img_caneta_rect))
                # Energético: valor 4
                elif bloco == 4:
                    rect = energetico_img.get_rect()
                    rect.x = coluna_contagem * lado_grade - 2
                    rect.y = linha_contagem * lado_grade - 2
                    self.energetico_list.append((energetico_img, rect))
                # Caipi: valor 5 (inverte os controles)
                elif bloco == 5:
                    rect = caipi_img.get_rect()
                    rect.x = coluna_contagem * lado_grade - 2
                    rect.y = linha_contagem * lado_grade - 2
                    self.caipi_list.append((caipi_img, rect))
                #hamburguer: valor 6
                elif bloco == 6:
                    rect = hamburguer_img.get_rect()
                    rect.x = coluna_contagem * lado_grade - 2
                    rect.y = linha_contagem * lado_grade - 2
                    self.hamburguer_list.append((hamburguer_img, rect)) 
                #Cafe: valor 7
                elif bloco == 7:
                    rect = cafe_img.get_rect()
                    rect.x = coluna_contagem * lado_grade - 2
                    rect.y = linha_contagem * lado_grade - 2
                    self.cafe_list.append((cafe_img, rect)) 
                    
        #Avançam os contadores para o proximo quadrado
                coluna_contagem += 1
            linha_contagem += 1

    def desenho(self, janela, camera_x=0):
            #Desenhar os blocos
            for bloco in self.bloco_list:
                janela.blit(bloco[0], (bloco[1].x - camera_x, bloco[1].y))
            
            #Desenhar os crachas
            for cracha in self.cracha_list:
                janela.blit(cracha[0], (cracha[1].x - camera_x, cracha[1].y))

            #Desenhar as canetas
            for caneta in self.caneta_list:
                janela.blit(caneta[0], (caneta[1].x - camera_x, caneta[1].y))

            #desenhar os energeticos
            for energetico in self.energetico_list:
                janela.blit(energetico[0],(energetico[1].x - camera_x, energetico[1].y))

            #desenhar as caipis
            for caipi in self.caipi_list:
                janela.blit(caipi[0],(caipi[1].x - camera_x, caipi[1].y))

            #Desenhar os hamburguers
            for hamburguer in self.hamburguer_list:
                janela.blit(hamburguer[0],(hamburguer[1].x - camera_x, hamburguer[1].y))

            #Desenhar os cafés
            for cafe in self.cafe_list:
                janela.blit(cafe[0],(cafe[1].x - camera_x, cafe[1].y))

 