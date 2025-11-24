class Settings():

    def __init__(self):

        # Configurações da tela
        self.screen_width = 800
        self.screen_height = 600
        self.bg_color = (0, 230, 230)
        self.ship_speed_factor = 0.25
        self.ship_limit = 3

        # Configurações dos projéteis
        self.bullet_speed_factor = 1
        self.bullet_width = 800
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3

        # Configurações dos alienígenas
        self.alien_speed_factor = 0.25
        self.fleet_drop_speed = 10
        self.fleet_direction = 1  # 1 representa a direita; -1 representa a esquerda