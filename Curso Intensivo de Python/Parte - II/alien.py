import pygame

from pygame.sprite import Sprite

class Alien(Sprite):
    """Um classe que representa uma único alienígena da frota."""

    def __init__(self, ai_settings, screen):
        """Inicializa o alienígena e define sua posição inicial."""
        super(Alien, self).__init__()
        self.screen = screen
        self.ai_settings = ai_settings

        # Carrega a imagem do alienígena e define seu atributo rect
        self.image = pygame.image.load('C:\\Users\\Mickael\\OneDrive\\Repositorios\\Livros\\Curso Intensivo de Python\\Parte - II\\imagens\\alien.png')
        self.rect = self.image.get_rect()

        # Inicia cada novo alienígena próximo à parte superior esquerda da tela
        self.rect.x = 0 #self.rect.width
        self.rect.y = 0 #self.rect.height

        # Armazena a posição exata do alienígena
        self.x = float(self.rect.x)

    def blitme(self):
        """Desenha o alienígena em sua posição atual."""
        self.screen.blit(self.image, self.rect)