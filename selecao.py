import os
import pygame


class TelaSelecao:
    def __init__(self, janela_largura, janela_altura):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        caminho_img = os.path.join(base_dir, 'img', 'tela_selecao.jpeg')


        self.fundo = pygame.image.load(caminho_img).convert()
        self.fundo = pygame.transform.scale(self.fundo, (janela_largura, janela_altura))


        self.selecionado = None    #começa assim pra só depois de apertar as setas o cursor aparecer


        #medidas dos campos
        self.react_menina = pygame.Rect(405, 290, 155, 215)
        self.react_menino = pygame.Rect(720, 290, 155, 215)
        self.cor_cursor = (255, 215, 0)


    def realizar_evento(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_LEFT, pygame.K_a):
                self.selecionado = 'Estudante 1'       #menina
            elif event.key in (pygame.K_RIGHT, pygame.K_d):
                self.selecionado = 'Estudante 2'    #menino
            elif event.key == pygame.K_RETURN and self.selecionado is not None:
                return self.selecionado
        return None


    def desenhar_seletor(self, janela, rect):
        tamanho = 28
        espessura = 6
        x, y, w, h = rect.x, rect.y, rect.width, rect.height


        pygame.draw.line(janela, self.cor_cursor, (x, y), (x + tamanho, y), espessura)
        pygame.draw.line(janela, self.cor_cursor, (x, y), (x, y + tamanho), espessura)
        pygame.draw.line(janela, self.cor_cursor, (x + w - tamanho, y), (x + w, y), espessura)
        pygame.draw.line(janela, self.cor_cursor, (x + w, y), (x + w, y + tamanho), espessura)
        pygame.draw.line(janela, self.cor_cursor, (x, y + h), (x + tamanho, y + h), espessura)
        pygame.draw.line(janela, self.cor_cursor, (x, y + h - tamanho), (x, y + h), espessura)
        pygame.draw.line(janela, self.cor_cursor, (x + w - tamanho, y + h), (x + w, y + h), espessura)
        pygame.draw.line(janela, self.cor_cursor, (x + w, y + h - tamanho), (x + w, y + h), espessura)


    def draw(self, janela):
        janela.blit(self.fundo, (0, 0))


        if self.selecionado == 'Estudante 1':
            self.desenhar_seletor(janela, self.react_menina)
        elif self.selecionado == 'Estudante 2':
            self.desenhar_seletor(janela, self.react_menino)


    def resetar(self):
        self.selecionado = None

