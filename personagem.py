import os
import pygame


class Personagem:
    def __init__(self, x, y, janela_largura, janela_altura, tipo = 'estudante1'):
        #posição inicial do personagem no mundo
        self.x = x
        self.y = y
        #tamanho do personagem
        self.width = 72
        self.height = 72
        #velocidade do deslocamento
        self.velocidade_normal = 5
        self.speed = self.velocidade_normal
        self.energetico_ate = 0
        self.caipi_ate = 0

        # Guarda o tamanho da tela
        self.janela_largura = janela_largura
        self.janela_altura = janela_altura

        prefixo = tipo.replace(" ", "").lower()

        # Carrega os frames da animação
        base_dir = os.path.dirname(os.path.abspath(__file__))
        fotos = [f'{prefixo}_parado.png', f'{prefixo}_caindo.png', f'{prefixo}_correndo1.png', f'{prefixo}_correndo2.png', f'{prefixo}_correndo3.png']
       
        imagens_brutas = []
        for nome in fotos:
            caminho = os.path.join(base_dir, 'img', nome)
            img = pygame.image.load(caminho).convert_alpha()
            imagens_brutas.append(img)

        #evita dar glitch na animação quando ele ficar parado ou correndo
        rects = [img.get_bounding_rect() for img in imagens_brutas]
        caixa_mestre = rects[0].unionall(rects[1:])

        frames = []
        for img in imagens_brutas:
            img_recortada = img.subsurface(caixa_mestre)
            img_final = pygame.transform.scale(img_recortada, (self.width, self.height))
            frames.append(img_final)

        #separando dos spites
        self.spite_parado = frames[0]
        self.sprite_caindo = frames[1]
        self.sprite_correndo = frames[2:5]

        #controles da animação
        self.image = self.spite_parado
        self.frame_atual = 0
        self.tempo_ultimo_frame = pygame.time.get_ticks()
        self.ultimo_tempo_chao = pygame.time.get_ticks()
        self.velocidade_animação = 100  #ms entre cada frame
        self.olhando_direita = True
       
        # Gravidade e pulos
        self.vel_y = 0
        self.gravity = 0.8
        self.jump_strength = -15 ##impulso do pulo
        self.on_ground = False

        #som do pulo
        self.som_pulo = pygame.mixer.Sound('som/jump.mp3')
        self.som_pulo.set_volume(0.3)  # abaixei o volume do som

        #musica de fundo
        self.musicafundo = pygame.mixer.Sound('som/backgroundmusic.mp3')

    def ativar_energetico(self):
        # A velocidade aumentada dura 6 segundos.
        self.energetico_ate = pygame.time.get_ticks() + 6000

    def inverter_controles(self):
        # A inversão dos controles dura 6 segundos.
        self.caipi_ate = pygame.time.get_ticks() + 6000


    #Função que define os movimentos
    def handle_movement(self, lista_blocos):
        dx = 0
        agora = pygame.time.get_ticks()

        if agora < self.energetico_ate:
            self.speed = 8
        else:
            self.speed = self.velocidade_normal

        controles_invertidos = agora < self.caipi_ate
        keys = pygame.key.get_pressed()


        #durante a inversão, o botão de pulo vira a seta pra baixo
        botao_pulo = (pygame.K_DOWN, pygame.K_s) if controles_invertidos else (pygame.K_UP, pygame.K_w)

        if (keys[botao_pulo[0]] or keys[botao_pulo[1]]) and self.on_ground:
            self.vel_y = self.jump_strength
            self.on_ground = False
            self.som_pulo.play() #toca o som do pulo

        #com os controles invertidos, esquerda move para a direita
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            if controles_invertidos:
                dx += self.speed
            else:
                dx -= self.speed

        #com os controles invertidos, direita move para a esquerda
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            if controles_invertidos:
                dx -= self.speed
            else:
                dx += self.speed

        # Aplica a gravidade
        self.vel_y += self.gravity
        if self.vel_y > 15:
            self.vel_y = 15

        # Movimentação e colisão horizontal
        self.x += dx
        self.x = max(0, min(self.x, self.janela_largura - self.width))
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
       
        for bloco in lista_blocos:
            plat_rect = bloco[1]
            if self.rect.colliderect(plat_rect):
                if dx > 0:
                    self.x = plat_rect.left - self.width
                elif dx < 0:
                    self.x = plat_rect.right

        
        # Movimentação e colisão vertical
        self.y += self.vel_y
        self.on_ground = False
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
       
        for bloco in lista_blocos:
            plat_rect = bloco[1]
            if self.rect.colliderect(plat_rect):
                if self.vel_y > 0:
                    self.y = plat_rect.top - self.height
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0:
                    self.y = plat_rect.bottom
                    self.vel_y = 0


        # Limite do chão da tela
        if self.y >= self.janela_altura - self.height:
            self.y = self.janela_altura - self.height
            self.vel_y = 0
            self.on_ground = True

        # Limite do topo da tela (teto)
        if self.y < 0:
            self.y = 0
            self.vel_y = 0

        #atualiza o frame no final do movimento
        self.atualizar_animacao(dx)


    def atualizar_animacao(self, dx):
        agora = pygame.time.get_ticks()

        #ultimo momento que ele toca no chão
        if self.on_ground:
            self.ultimo_tempo_chao = agora

        tempo_no_ar = agora - self.ultimo_tempo_chao

        #caindo
        if self.vel_y > 2.5 and tempo_no_ar > 80:
            imagem = self.sprite_caindo
            self.frame_atual = 0

        #correndo
        elif dx != 0 and (self.on_ground or tempo_no_ar <= 80):
            if agora - self.tempo_ultimo_frame > self.velocidade_animação:
                self.tempo_ultimo_frame = agora
                self.frame_atual = (self.frame_atual + 1) % len(self.sprite_correndo)
            imagem = self.sprite_correndo[self.frame_atual]

        #parado
        else:
            imagem = self.spite_parado
            self.frame_atual = 0

        #direção do olhar (direita)
        if dx > 0:
            self.olhando_direita = True
        elif dx < 0:
            self.olhando_direita = False

        #esquerda
        if not self.olhando_direita:
            imagem = pygame.transform.flip(imagem, True, False)

        self.image = imagem

    def draw(self, janela, camera_x=0):
        janela.blit(self.image, (self.x - camera_x, self.y))
