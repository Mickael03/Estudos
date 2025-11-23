import pygame
import game_functions as gf

from settings import Settings
from ship import Ship
from alien import Alien
from pygame.sprite import Group

def run_game():

    # Inicializa o jogo e cria um objeto para a tela
    pygame.init()

    # Confugurações da tela
    ai_settings = Settings() # Configurações
    screen = pygame.display.set_mode((ai_settings.screen_width, ai_settings.screen_height)) # dimensões
    pygame.display.set_caption("Alien Invasion") # título da janela
    
    # Cria uma espaçonave. um grupo de projéteis e um grupo de alienígenas
    ship = Ship(ai_settings,screen)
    bullets = Group()
    aliens = Group()

    # Cria a frota de alienígenas
    gf.create_fleet(ai_settings, screen, ship, aliens)

    # Inicia o laço de eventos
    while True:
        
        # Verifica eventos de teclado e mouse
        gf.check_events(ai_settings, screen, ship, bullets)
        
        # verificar a condições da nave
        ship.upgrade()

        # Livra-se dos projéteis que desapareceram
        gf.update_bullets(bullets)
        
        # Atualiza a posição dos alienígenas
        gf.update_aliens(ai_settings, aliens)

        # Atualiza a tela
        gf.update_screen(ai_settings, screen, ship, aliens, bullets)

run_game()