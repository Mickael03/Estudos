import pygame
import game_functions as gf

from settings import Settings
from ship import Ship
from alien import Alien
from pygame.sprite import Group
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard

def run_game():

    # Inicializa o jogo e cria um objeto para a tela
    pygame.init()

    # Confugurações da tela
    ai_settings = Settings() # Configurações
    screen = pygame.display.set_mode((ai_settings.screen_width, ai_settings.screen_height)) # dimensões
    pygame.display.set_caption("Alien Invasion") # título da janela
    play_button = Button(ai_settings, screen, "Play") # Botão de Play
    
    # Cria uma instância para armazenar estatísticas do jogo
    stats = GameStats(ai_settings)
    sb = Scoreboard(ai_settings, screen, stats)

    # Cria uma espaçonave. um grupo de projéteis e um grupo de alienígenas
    ship = Ship(ai_settings,screen)
    bullets = Group()
    aliens = Group()

    # Cria a frota de alienígenas
    gf.create_fleet(ai_settings, screen, ship, aliens)

    # Inicia o laço de eventos
    while True:
        
        # Verifica eventos de teclado e mouse
        gf.check_events(ai_settings, screen, stats, sb, play_button, ship, aliens, bullets)
        
        if stats.game_active:

            # verificar a condições da nave
            ship.upgrade()

            # Livra-se dos projéteis que desapareceram
            gf.update_bullets(ai_settings, screen, stats, sb, ship, aliens, bullets)
            
            # Atualiza a posição dos alienígenas
            gf.update_aliens(ai_settings, screen, stats, sb, ship, aliens, bullets)

        # Atualiza a tela
        gf.update_screen(ai_settings, screen, stats, sb, ship, aliens, bullets, play_button)

run_game()