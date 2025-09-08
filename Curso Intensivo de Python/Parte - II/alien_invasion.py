import pygame
import game_functions as gf

from settings import Settings
from ship import Ship

def run_game():

    # Inicializa o jogo e cria um objeto para a tela
    pygame.init()

    # Confugurações da tela
    ai_settings = Settings() # Configurações
    screen = pygame.display.set_mode((ai_settings.screen_width, ai_settings.screen_height)) # dimensões
    pygame.display.set_caption("Alien Invasion") # título da janela
    
    # Cria a nave
    ship = Ship(screen)

    # Inicia o laço de eventos
    while True:
        
        # Verifica eventos de teclado e mouse
        gf.check_events()

        # Atualiza a tela
        gf.update_screen(ai_settings, screen, ship)

run_game()