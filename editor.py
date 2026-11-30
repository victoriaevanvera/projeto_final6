import os
import ast
import pygame

# Mesmas dimensões 
janela_largura = 1280
janela_altura = 720
lado_grade = 40
largura_mundo = 7 * janela_largura 
total_colunas = largura_mundo // 40   # 224 colunas
total_linhas = 720 // 40              # 18 linhas

#Matriz inicial
#Recuperar progresso e pequenas alterações
print("Insira sua matriz (ou digite 'n' para começar do zero):")
entrada = input().strip()

# Inicia a matriz toda vazia (0 = vazio)
if entrada.lower() == 'n' or entrada == '':
    dados_mundo = [[0 for _ in range(total_colunas)] for _ in range(total_linhas)]
#Matriz já feita
else:
    # Lê todas as linhas coladas até encontrar o ']' final
    linhas_coladas = [entrada]
    while not linhas_coladas[-1].endswith(']'):
        linhas_coladas.append(input().strip())

    texto_completo = "".join(linhas_coladas)
    if "=" in texto_completo:
        texto_completo = texto_completo.split("=", 1)[1].strip()
        
    dados_mundo = ast.literal_eval(texto_completo)

#Inicia o Pygame
pygame.init()

tela = pygame.display.set_mode((janela_largura, janela_altura))
pygame.display.set_caption('Editor de Fases - Clique: Alternar | S: Salvar Matriz')
clock = pygame.time.Clock()

base_dir = os.path.dirname(os.path.abspath(__file__))

# fundos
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
for caminho in nomes_fundos:
    img = pygame.image.load(os.path.join(base_dir, caminho)).convert()
    img = pygame.transform.scale(img, (janela_largura, janela_altura))
    fundos.append(img)

#Imagem do Tijolo: carrega e dimensiona
tijolo_img = pygame.image.load(os.path.join(base_dir, 'img/tijolo.jpeg')).convert()
tijolo_img = pygame.transform.scale(tijolo_img, (lado_grade, lado_grade))

# Calcula a Matriz total
largura_mundo = len(fundos) * janela_largura
total_colunas = largura_mundo // lado_grade   # 224 colunas (32 * 7)
total_linhas = janela_altura // lado_grade    # 18 linhas



#Quantos pixels deslizou para a direita
camera_x = 0
#Quantos pixels anda a cada frame
velocidade_camera = 20
clicando = False  # Evita múltiplas trocas 

#Grade == delimitação
def desenhar_grade(superficie, cam_x):
    cor_linha = (255, 255, 255)
    offset_x = -(cam_x % lado_grade)
    for x in range(int(offset_x), janela_largura, lado_grade):
        pygame.draw.line(superficie, cor_linha, (x, 0), (x, janela_altura), 1)
    for y in range(0, janela_altura, lado_grade):
        pygame.draw.line(superficie, cor_linha, (0, y), (janela_largura, y), 1)

#Converte o desenho em Matriz
def desenhar_blocos(superficie, cam_x):
    for linha_idx, linha in enumerate(dados_mundo):
        for col_idx, valor in enumerate(linha):
            # Desenha tijolo onde for 1 -- para adicionar mais objetos adicione mais números (mais if)
            if valor == 1:  
                pos_x = col_idx * lado_grade - cam_x
                pos_y = linha_idx * lado_grade

                # Só desenha o que estiver visível na tela atual
                if -lado_grade <= pos_x <= janela_largura:
                    superficie.blit(tijolo_img, (pos_x, pos_y))


#IMPRIME A MATRIZ NO TERMINAL 
##Copiar e colar no dados_mundo na main.py
def imprimir_matriz():
    print("dados_mundo = [")
    for linha in dados_mundo:
        print("    " + str(linha).replace(" ", "") + ",")
    print("]\n")

rodando = True
while rodando:
    for event in pygame.event.get():
        #Fechar a tela -- imprime a matriz
        if event.type == pygame.QUIT:
            imprimir_matriz()
            rodando = False
        #Clicar no S (salva o progresso) -- imprime a matriz
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_s:
                imprimir_matriz()

    # Movimento da câmera pelas Setas
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_RIGHT]:
        camera_x += velocidade_camera
    if teclas[pygame.K_LEFT]:
        camera_x -= velocidade_camera
    #limite da tela
    camera_x = max(0, min(camera_x, largura_mundo - janela_largura))

    # Lógica do clique na grade 
    mouse_botoes = pygame.mouse.get_pressed()
    #Detecta o clique
    if mouse_botoes[0] and not clicando:
        clicando = True
        mouse_x, mouse_y = pygame.mouse.get_pos()
        
        #Soma camera_x para chegar a coluna exata no mapa
        coluna = (mouse_x + camera_x) // lado_grade
        linha = mouse_y // lado_grade

        if 0 <= linha < total_linhas and 0 <= coluna < total_colunas:
            # Alterna entre 0 (vazio) e 1 (tijolo) - para mais objetos: (valor + 1) % 3
            dados_mundo[linha][coluna] = 1 if dados_mundo[linha][coluna] == 0 else 0

    #soltou o botão do mouse
    if not mouse_botoes[0]:
        clicando = False

    #Desenha as camadas
    for indice, fundo in enumerate(fundos):
        tela.blit(fundo, (indice * janela_largura - camera_x, 0))

    desenhar_blocos(tela, camera_x)
    desenhar_grade(tela, camera_x)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
