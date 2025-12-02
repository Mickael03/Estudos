class Settings():
    """Uma classe para armazenar todas as configurações do jogo Alien Invasion."""

    def __init__(self):
        """Inicializa as configurações do jogo."""

        # Configurações da tela
        self.screen_width = 800
        self.screen_height = 600
        self.bg_color = (0, 230, 230)
        self.ship_limit = 3

        # Configurações dos projéteis
        self.bullet_width = 800
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3

        # Configurações dos alienígenas
        self.fleet_drop_speed = 10
        self.fleet_direction = 1

        #A taxa com que a velocidade do jogo aumenta
        self.speedup_scale = 1.1
        # Taxa com que o valor dos alienígenas aumenta
        self.score_scale = 1.5
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Inicializa as configurações que mudam ao longo do jogo."""

        self.bullet_speed_factor = 1
        self.alien_speed_factor = 0.25
        self.ship_speed_factor = 0.25
        
        # fleet_direction igual a 1 representa a direita; -1 representa a esquerda.
        self.fleet_direction = 1

        # Pontuação
        self.alien_points = 50

    def increase_speed(self):
        """Aumenta as configurações de velocidade e os pontos para cada alienígena."""
        self.ship_speed_factor *= self.speedup_scale
        self.bullet_speed_factor *= self.speedup_scale
        self.alien_speed_factor *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)
        print(self.alien_points)