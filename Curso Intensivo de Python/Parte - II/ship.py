import pygame

class Ship():
    """Uma classe para gerenciar a espaçonave."""

    def __init__(self, screen):
        """Inicializa a espaçonave e define sua posição inicial."""
        self.screen = screen

        # Carrega a imagem da espaçonave e obtém seu rect.
        self.caminho = 'c:\\Users\\Mickael\\OneDrive\\Repositorios\\Livros\\Curso Intensivo de Python\\Parte - II\\'
        self.image = pygame.image.load(self.caminho + 'imagens\\ship.png')
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        # Inicia cada nova espaçonave na parte inferior central da tela.
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

    def blitme(self):
        """Desenha a espaçonave em sua posição atual."""
        self.screen.blit(self.image, self.rect)