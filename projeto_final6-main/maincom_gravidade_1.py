import pygame
from plataformas import plataformas, colocar_plataformas

#teste da inicialização e input (com gravidade)
pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

screen= pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption("Na Hora da Prova!")
clock = pygame.time.Clock()     #controla o FPS

class Player:
    def __init__(player, x, y):
        player.x = x
        player.y = y
        player.width = 40
        player.height = 40
        player.color = [3, 0, 207]
        player.speed = 5

        #gravidade de pulos
        player.vel_y = 0
        player.gravity = 0.8
        player.jump_strength = -15
        player.on_ground = False


    def handle_moviment(player):  #tem que fazer a classe player pra colocar isso, to fazendo no main só pq é mais fácil agora :)
        dx = 0
        
        keys = pygame.key.get_pressed()  #são as teclas que serão pressikonadas
        
        if (keys[pygame.K_w] or keys[pygame.K_UP]) and player.on_ground:   #checando se começou a andar
            player.vel_y = player.jump_strength #aí tem que fazer player_y -= player_speed  que vai movimentar ele 
            player.on_ground = False
        
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= player.speed  #aí tem que fazer player_x -= player_speed  que vai movimentar ele
        
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += player.speed

        player.vel_y += player.gravity

        if player.vel_y >15:
            player.vel_y = 15

        #movimentação horizontal e colisao horizontal
        player.x += dx
        player.x = max(0, min(player.x, SCREEN_WIDTH - player.width))
        player_rect = pygame.Rect(player.x, player.y, player.width, player.height)
        for plat in plataformas:
            plat_rect = pygame.Rect(plat[0], plat[1], plat[2], plat[3])
            if player_rect.colliderect(plat_rect): #travando no canto da plataforma
                if dx > 0:
                    player.x = plat[0] - player.width
                elif dx < 0:
                    player.x = plat[0] + plat[2]

        #movimentação vertical e colisao vertical
        player.y += player.vel_y
        player.on_ground = False
        player_rect = pygame.Rect(player.x, player.y, player.width, player.height)
        for plat in plataformas:
            plat_rect = pygame.Rect(plat[0], plat[1], plat[2], plat[3])
            if player_rect.colliderect(plat_rect):
                if player.vel_y > 0: #em cima da plataforma
                    player.y = plat[1] - player.height
                    player.vel_y = 0
                    player.on_ground = True
                elif player.vel_y < 0: #batendo embaixo
                    player.y = plat[1] + plat[3]
                    player.vel_y = 0

        if player.y >= SCREEN_HEIGHT - player.height:
            player.y = SCREEN_HEIGHT - player.height
            player.vel_y = 0
            player.on_ground = True

    def draw(player):
        screen.fill([255, 130, 218])  #pintei o fundo só pra fazer de exemplo
        pygame.draw.rect(screen, player.color, [player.x, player.y, player.width, player.height]) #aqui é o personagem no plano (x,y)

player = Player(380, 280)
gameloop= True

if __name__ == "__main__":
    while gameloop:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  #se a pessoa fechou o jogo
                gameloop = False

        player.handle_moviment()
        player.draw()
        colocar_plataformas(screen)
        pygame.display.update()
        clock.tick(60)