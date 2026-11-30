import pygame
from pygame.locals import *
from personagem import Personagem
from mundo import Mundo

pygame.init()

# Janela de Jogo
janela_largura = 1280
janela_altura = 720
lado_grade = 40

janela = pygame.display.set_mode((janela_largura, janela_altura))
pygame.display.set_caption('Jogo de IP : Equipe 6')
clock = pygame.time.Clock()


#imagens do cenario completo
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
# definindo o tamanho da largura 
largura_mundo = len(fundos) * janela_largura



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

# Loop Único de Jogo
correr = True

while correr:
    #veridica os eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            correr = False

    #atualiza a mov
    player.handle_movement(mundo.bloco_list)

    #calcula a posicao da camera
    camera_x = player.x - janela_largura // 2

    #nao deixa a camera ultrapassar o mapa
    camera_x = max(0, min(camera_x, largura_mundo - janela_largura))


    for indice, fundo in enumerate(fundos):
        posicao_x = indice * janela_largura - camera_x
        janela.blit(fundo, (posicao_x, 0))

    mundo.desenho(janela)

    player.draw(janela, camera_x)

    pygame.display.update()

    clock.tick(60)

pygame.quit()