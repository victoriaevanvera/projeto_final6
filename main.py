import pygame
from pygame.locals import *
from personagem import Personagem #Arquivo do personagem
from mundo import Mundo  #Arquivo do mundo

pygame.init()

# Janela de Jogo (definições)
janela_largura = 1280
janela_altura = 720
lado_grade = 40

janela = pygame.display.set_mode((janela_largura, janela_altura))
pygame.display.set_caption('Jogo de IP : Equipe 6')
clock = pygame.time.Clock()

# Imagem de fundo
fundo_img = pygame.image.load('img/fundo.jpeg')
fundo_img = pygame.transform.scale(fundo_img, (janela_largura, janela_altura))


# Função para desenhar a grade (opcional)
def desenhar_grade(tela):
    cor_linha = (255, 255, 255)  # cor branca 
    
    # Linhas verticais (32 colunas)
    for x in range(0, janela_largura, lado_grade):
        pygame.draw.line(tela, cor_linha, (x, 0), (x, janela_altura), 1)
        
    # Linhas horizontais (18 linhas)
    for y in range(0, janela_altura, lado_grade):
        pygame.draw.line(tela, cor_linha, (0, y), (janela_largura, y), 1)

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
player = Personagem(100, 600, janela_largura, janela_altura)

# Loop Único de Jogo
correr = True
while correr:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            correr = False

    player.handle_movement(mundo.bloco_list)

    #Desenha em ordem
    janela.blit(fundo_img, (0, 0))
    #Para ativar a grade basta apagar a #: 
    #desenhar_grade(janela)
    mundo.desenho(janela)  
    player.draw(janela)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
