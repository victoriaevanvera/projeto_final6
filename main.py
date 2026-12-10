import pygame
from pygame.locals import *
from personagem import Personagem
from mundo import Mundo  
from selecao import TelaSelecao

pygame.init()

#sons
som_game_over = pygame.mixer.Sound('som/gameover.mp3')
som_vitoria = pygame.mixer.Sound('som/victory.mp3')
som_select = pygame.mixer.Sound('som/select.mp3')
som_item = pygame.mixer.Sound('som/item.mp3')
som_item.set_volume(0.3)

pygame.mixer.music.load('som/musicatelainicio.mp3')
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

# Definição da janela de jogo
janela_largura = 1280
janela_altura = 720
lado_grade = 40

janela = pygame.display.set_mode((janela_largura, janela_altura), vsync=1)
pygame.display.set_caption('Jogo de IP : Equipe 6')
clock = pygame.time.Clock()

fundo = pygame.image.load('img/pano_final.png').convert()

proporcao = fundo.get_width() / fundo.get_height()
largura_mundo = int(janela_altura * proporcao)
fundo = pygame.transform.scale(fundo, (largura_mundo, janela_altura))

# carregamento das telas do jogo
tela_inicial = pygame.image.load('img/tela_inicial.jpg')
tela_instrucoes = pygame.image.load("img/tela_instrucoes.png")
tela_derrota = pygame.image.load('img/tela_derrota.jpg')
tela_vitoria = pygame.image.load('img/tela_vitoria.jpg')

#fonte cronometro
fonte_cronometro = pygame.font.Font(None, 40)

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
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,7,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,1,0,0,0,0,0,0,0,4,0,0,0,0,0,0,0,0,0,0,5,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,1,1,1,0,0,0,1,1,1,1,1,1,1,1,1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1],
    [0,0,0,0,0,0,7,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0],
    [0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,4,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,0,0,0,1,0,0,1,1,0,0,0,0,0,1,0,0,0,1,0,0,0,3,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,4,0,0,0,0,0,3,0,0,0,0,0,5,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,1,1,1,0,0,0,0,0,0,0,1,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,1,0,0,0,0,1,1,1,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,4,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,0,0,0,1,1,1,0,0,1,1,1,0,0,0,0,0,0,0,1,1,1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,6,0,0,0,6,0,0,0,0,1,0,0,0,0,0,0,0,3,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,1,1,1,1,1,1,1,0,0,0,1,0,0,0,0,0,0,1,1,1,0,0,0,1,1,1,1,1,1,1,1,1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6,0,0,0,6,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,6,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,3,0,0,0,3,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,1,1,1,0,1,1,1,1,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,1,1,1,1,1,0,0,0,0,0,0,1,0,0,0,0,0,4,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,4,0,0,0,0,0,0,1,0,0,0,1,1,0,0,0,0,0,4,0,0,0,0,0,7,1,0,0,0,3,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,5,0,0,0,0,0,0,0,0,0,6,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,1,1,1,0,0,0,0,0,0,0,1,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,1,1,1,0,0,1,0,0,0,5,0,0,0,0,0,0,0,0,0,5,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,5,0,0,0,0,6,0,0,0,0,0,5,0,0,0,0,0,0,0,0,7,0,0,0,1,0,0,0,1,0,0,0,0,3,0,0,0,3,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0],
    [0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,1,1,1,0,0,0,0,0,0,0,1,1,1,0,0,1,0,0,1,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,1,1,1,1,1,1,1,1,1,0,0,1,0,0,0,0,0,0,0,3,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,1,7,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,3,0,0,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6,0,1,0,0,0,7,0,0,5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7,0,0,0,0,0,0,0,0,0,0,0,4,0,0,0,0,0,0,0,0,0,0,0,7,0,0],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

colunas = largura_mundo // lado_grade

for linha in dados_mundo:
    linha[:] = (linha + [0] * colunas)[:colunas]

dados_mundo[-1] = [1] * colunas

# Criando os objetos
mundo = Mundo(dados_mundo, lado_grade) 
tela_selecao = TelaSelecao(janela_largura, janela_altura)
player = None

# Configuração dos placares
fonte_hud = pygame.font.SysFont('arial', 32, bold=True)
icone_cracha_hud = pygame.image.load('img/coletavel_cracha.png').convert_alpha()
icone_cracha_hud = pygame.transform.scale(icone_cracha_hud, (36, 36))
icone_caneta_hud = pygame.image.load('img/coletavel_caneta.png').convert_alpha()
icone_caneta_hud = pygame.transform.scale(icone_caneta_hud, (36, 36))
icone_energetico_hud = pygame.image.load('img/coletavel_energetico.png').convert_alpha()
icone_energetico_hud = pygame.transform.scale(icone_energetico_hud, (36, 36))
icone_caipi_hud = pygame.image.load('img/coletavel_caipi.png').convert_alpha()
icone_caipi_hud = pygame.transform.scale(icone_caipi_hud, (36, 36))
icone_hamburguer_hud = pygame.image.load('img/coletavel_hamburguer.png').convert_alpha()
icone_hamburguer_hud = pygame.transform.scale(icone_hamburguer_hud, (36, 36))
icone_cafe_hud = pygame.image.load('img/coletavel_cafe.png').convert_alpha()
icone_cafe_hud = pygame.transform.scale(icone_cafe_hud, (36, 36))

#função para reiniciar o jogo
def reiniciar_jogo():
    global tempo_restante, estado_tela, mundo, crachas_coletados, tela_selecao, canetas_coletadas, hamburgueres_coletados, player, cafe_ate
    tela_selecao = TelaSelecao(janela_largura, janela_altura)
    tempo_restante = tempo_limite
    estado_tela = "inicial" #ele volta p tela inicial quando vc tenta de novo
    mundo = Mundo(dados_mundo, lado_grade)
    crachas_coletados = 0
    canetas_coletadas = 0
    hamburgueres_coletados = 0
    cafe_ate = 0
    #para a musica de vitoria ou derrota quando reinicia
    som_game_over.stop()
    som_vitoria.stop()
    pygame.mixer.music.load('som/musicatelainicio.mp3')
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)

# variavel do estado da telaa
estado_tela = 'inicial' 

# duração incial 
tempo_limite = 91
tempo_restante = tempo_limite

# Loop do Jogo
crachas_coletados = 0
total_crachas = len(mundo.cracha_list)
canetas_coletadas = 0
minimo_canetas = 20
hamburgueres_coletados = 0
max_hamburgueres = 3
cafe_ate = 0
correr = True
while correr:
    for event in pygame.event.get():
        #Encerra ao clicar no x vermelho
        if event.type == pygame.QUIT:
            correr = False

        if event.type == pygame.KEYDOWN:
            if estado_tela != "jogando":
                som_select.play() 
            #reiniciar o jogo ao clicar a tecla P
            if event.key == pygame.K_p:   
                reiniciar_jogo()         
            #inicia o jogo a partir da tela inicial
            if estado_tela == "inicial" and event.key == pygame.K_RETURN:
                estado_tela = "instrucoes"

            elif estado_tela == "instrucoes" and event.key == pygame.K_RETURN:
                estado_tela = "selecao"

            #reinicia o jogo na vitoria ou na derrota
            elif estado_tela in ("derrota", "vitoria") and event.key == pygame.K_RETURN:
                reiniciar_jogo()

            elif estado_tela == "selecao":
                personagem_escolhido = tela_selecao.realizar_evento(event)
                if personagem_escolhido is not None:
                    player = Personagem(100, 600, largura_mundo, janela_altura, tipo=personagem_escolhido)
                    estado_tela = "jogando"
                    #musica de fundo quando a partida inicia
                    pygame.mixer.music.load('som/backgroundmusic.mp3')
                    pygame.mixer.music.set_volume(0.3)
                    pygame.mixer.music.play(-1)

    
    tempo_frame = clock.tick(60) #calcula os milissegundos desde o ultimo frame

    #colocar a tela inicial
    if estado_tela == 'inicial':
        janela.blit(tela_inicial, (0, 0))

    elif estado_tela == "instrucoes":
        janela.blit(tela_instrucoes, (0,0))

    elif estado_tela == 'selecao':
        tela_selecao.draw(janela)

    # jogo em si
    elif estado_tela == 'jogando':
        #Aplica as movimentações e gravidade
        player.handle_movement(mundo.bloco_list)

        # Coleta dos crachás (iterando numa cópia da lista para poder remover)
        for cracha in mundo.cracha_list[:]:
            if player.rect.colliderect(cracha[1]):
                mundo.cracha_list.remove(cracha)
                crachas_coletados += 1
                som_item.play()

        #Coleta das canetas
        for caneta in mundo.caneta_list[:]:
            if player.rect.colliderect(caneta[1]):
                mundo.caneta_list.remove(caneta)
                canetas_coletadas += 1
                som_item.play()

        #coleta o energético
        for energetico in mundo.energetico_list[:]:
            if player.rect.colliderect(energetico[1]):
                mundo.energetico_list.remove(energetico)
                player.ativar_energetico()
                som_item.play()

        #coleta a caipirinha
        for caipi in mundo.caipi_list[:]:
            if player.rect.colliderect(caipi[1]):
                mundo.caipi_list.remove(caipi)
                player.inverter_controles()
                som_item.play()

        #coleta o hambúrguer
        for hamburguer in mundo.hamburguer_list[:]:
            if player.rect.colliderect(hamburguer[1]):
                mundo.hamburguer_list.remove(hamburguer)
                hamburgueres_coletados += 1
                som_item.play()

        #coleta do café
        for cafe in mundo.cafe_list[:]:
            if player.rect.colliderect(cafe[1]):
                mundo.cafe_list.remove(cafe)
                tempo_restante += 5
                cafe_ate = pygame.time.get_ticks() + 5000
                som_item.play()

        #camera_x = Quantos pixels deslizou para direita
        #Centraliza a camera
        camera_x = int(player.x - janela_largura // 2)
        camera_x = max(0, min(camera_x, largura_mundo - janela_largura))

        #Não deixa a camera ultrapassar o mapa
        camera_x = max(0, min(camera_x, largura_mundo - janela_largura))

        #Desenho em camadas == ordem dos planos
        area_visivel = pygame.Rect(camera_x, 0, janela_largura, janela_altura)
        janela.blit(fundo, (0, 0), area_visivel)

        #Para ativar a grade basta apagar a #:  
        # desenhar_grade(janela, camera_x)
        mundo.desenho(janela, camera_x)  
        player.draw(janela, camera_x)

        # Desenho do placar (posição fixa na tela, sem camera_x)
        caixa_cracha = pygame.Rect(1127, 12, 150, 52)
        pygame.draw.rect(janela, (255, 255, 255), caixa_cracha, border_radius=8)
        pygame.draw.rect(janela, (0, 0, 0), caixa_cracha, width=2, border_radius=8)
        janela.blit(icone_cracha_hud, (1135, 20))
        texto_placar_cracha = fonte_hud.render(f"{crachas_coletados}/{total_crachas}", True, (0, 0, 0))
        janela.blit(texto_placar_cracha, (1180, 22))

        caixa_caneta = pygame.Rect(967, 12, 150, 52)
        pygame.draw.rect(janela, (255, 255, 255), caixa_caneta, border_radius=8)
        pygame.draw.rect(janela, (0, 0, 0), caixa_caneta, width=2, border_radius=8)
        janela.blit(icone_caneta_hud, (965, 20))
        texto_placar_caneta = fonte_hud.render(f"{canetas_coletadas}/{minimo_canetas}", True, (0, 0, 0))
        janela.blit(texto_placar_caneta, (1010, 22))

        caixa_hamburguer = pygame.Rect(807, 12, 150, 52)
        pygame.draw.rect(janela, (255, 255, 255), caixa_hamburguer, border_radius=8)
        pygame.draw.rect(janela, (0, 0, 0), caixa_hamburguer, width=2, border_radius=8)
        janela.blit(icone_hamburguer_hud, (815, 20))
        texto_placar_hamburguer = fonte_hud.render(f"{hamburgueres_coletados}/{max_hamburgueres}", True, (0, 0, 0))
        janela.blit(texto_placar_hamburguer, (860, 22))


        #para mostrar na tela o coletavel enquanto ta ativo

        agora = pygame.time.get_ticks()
    
        if player.energetico_ate > agora:
            segundos = (player.energetico_ate - agora + 999) // 1000
            janela.blit(icone_energetico_hud, (20, 65))
            texto = fonte_hud.render(f"Velocidade aumentada: {segundos}s", True, (255, 255, 255))
            janela.blit(texto, (64, 68))

        if player.caipi_ate > agora:
            segundos = (player.caipi_ate - agora + 999) // 1000
            janela.blit(icone_caipi_hud, (20, 105))
            texto = fonte_hud.render(f"Controles invertidos: {segundos}s", True, (255, 190, 190))
            janela.blit(texto, (64, 108))

        if cafe_ate > agora:
            texto = fonte_hud.render(f"+5 segundos", True, (255, 255, 255))
            janela.blit(texto, (75, 18))

        #Faz a passagem do tempo
        tempo_restante -= tempo_frame / 1000   # <- essa linha
        if tempo_restante <= 0 or hamburgueres_coletados >= max_hamburgueres:
            tempo_restante = 0
            estado_tela = 'derrota'
            pygame.mixer.music.stop()
            som_game_over.play()
        elif crachas_coletados == total_crachas and canetas_coletadas >= minimo_canetas:
            estado_tela = 'vitoria'
            pygame.mixer.music.stop()
            som_vitoria.play()

        #mostra o tempo na tela
        texto_cronometro = fonte_cronometro.render(str(int(tempo_restante)), True, (255, 255, 255))
        janela.blit(texto_cronometro, (20, 20))

    #colcoa a tela de derrota
    elif estado_tela == "derrota":
        janela.blit(tela_derrota, (0, 0))

    #colocar a tela de vitoria
    elif estado_tela == 'vitoria':
        janela.blit(tela_vitoria, (0, 0))
   
    #Atualiza janela
    pygame.display.update()
    

pygame.quit()
