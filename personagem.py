import pygame

class Personagem:
    def __init__(self, x, y, janela_largura, janela_altura):
        self.x = x
        self.y = y
        self.width = 72
        self.height = 72
        self.speed = 5

        # Guarda o tamanho da tela recebido do arquivo principal
        self.janela_largura = janela_largura
        self.janela_altura = janela_altura

        # Carrega e ajusta o tamanho da imagem do personagem (para ele n ficar flutuando na linha)
        img_bruta = pygame.image.load('img/personagem.png').convert_alpha()
        area_util = img_bruta.get_bounding_rect()
        img_recortada = img_bruta.subsurface(area_util)
        self.image = pygame.transform.scale(img_recortada, (self.width, self.height))

        # Gravidade e pulos
        self.vel_y = 0
        self.gravity = 0.8
        self.jump_strength = -15 ##Pulo
        self.on_ground = False

    #Função que define os movimentos
    def handle_movement(self, lista_blocos):
        dx = 0
        keys = pygame.key.get_pressed()
        
        if (keys[pygame.K_w] or keys[pygame.K_UP]) and self.on_ground:
            self.vel_y = self.jump_strength
            self.on_ground = False
        
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= self.speed
        
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += self.speed

        # Aplica gravidade
        self.vel_y += self.gravity
        if self.vel_y > 15:
            self.vel_y = 15

        # Movimentação e colisão horizontal
        self.x += dx
        self.x = max(0, min(self.x, self.janela_largura - self.width))
        personagem_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        for bloco in lista_blocos:
            plat_rect = bloco[1]
            if personagem_rect.colliderect(plat_rect):
                if dx > 0:
                    self.x = plat_rect.left - self.width
                elif dx < 0:
                    self.x = plat_rect.right

        # Movimentação e colisão vertical
        self.y += self.vel_y
        self.on_ground = False
        personagem_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        for bloco in lista_blocos:
            plat_rect = bloco[1]
            if personagem_rect.colliderect(plat_rect):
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

    def draw(self, janela):
        janela.blit(self.image, (self.x, self.y))
