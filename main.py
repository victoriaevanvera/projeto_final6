import pygame
from pygame.locals import *
from personagem import Personagem
from mundo import Mundo  

pygame.init()

# Definição da janela de jogo
janela_largura = 1280
janela_altura = 720
lado_grade = 40

janela = pygame.display.set_mode((janela_largura, janela_altura))
pygame.display.set_caption('Jogo de IP : Equipe 6')
clock = pygame.time.Clock()

# Imagens de fundo/cenário completo
nomes_fundos = [
    'img/fundo_01_cfch.jpeg',
    'img/fundo_02_cac.jpeg',
    'img/fundo_03_ctg.jpeg',
    'img/fundo_04_area_2.jpeg',
    'img/fundo_05_observatorio.jpeg',
    'img/fundo_06_ccen.jpeg',
    'img/fundo_07_cin.jpeg'
]

fundos = []

# redimensiona as imagens 
for caminho in nomes_fundos:
    imagem = pygame.image.load(caminho).convert()
    imagem = pygame.transform.scale(
        imagem, (janela_largura, janela_altura)
    )
    fundos.append(imagem)

#Largura total == todas as telas
largura_mundo = len(fundos) * janela_largura

# Grade (opcional)
def desenhar_grade(tela, camera_x=0):
    cor_linha = (255, 255, 255)
    
    offset_x = -(camera_x % lado_grade)
    for x in range(int(offset_x), janela_largura, lado_grade):
        pygame.draw.line(tela, cor_linha, (x, 0), (x, janela_altura), 1)
        
    for y in range(0, janela_altura, lado_grade):
        pygame.draw.line(tela, cor_linha, (0, y), (janela_largura, y), 1)

#Matriz de posição no mapa == USAR editor.py
dados_mundo = [
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,0,0,0,0,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,0,0,0,0,0,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[0,0,1,1,1,1,1,1,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,0,0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[0,0,0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
]

# Criando os objetos
mundo = Mundo(dados_mundo, lado_grade) 
player = Personagem(100, 600, largura_mundo, janela_altura)

# Loop do Jogo
correr = True
while correr:
    for event in pygame.event.get():
        #Encerra ao clicar no x vermelho
        if event.type == pygame.QUIT:
            correr = False

    #Aplica as movimentações e gravidade
    player.handle_movement(mundo.bloco_list)

    #camera_x = Quantos pixels deslizou para direita
    #Centraliza a camera
    camera_x = player.x - janela_largura // 2

    #Nao deixa a camera ultrapassar o mapa
    camera_x = max(0, min(camera_x, largura_mundo - janela_largura))

    #Desenho em camadas == ordem dos planos
    for indice, fundo in enumerate(fundos):
        posicao_x = indice * janela_largura - camera_x
        janela.blit(fundo, (posicao_x, 0))

    #Para ativar a grade basta apagar a #:  
    # desenhar_grade(janela, camera_x)
    mundo.desenho(janela, camera_x)  
    player.draw(janela, camera_x)
   
    #Atualiza janela
    pygame.display.update()
    clock.tick(60)

pygame.quit()