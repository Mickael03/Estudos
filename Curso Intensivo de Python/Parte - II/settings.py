class Settings():

    def __init__(self):

        # Configurações da tela
        self.screen_width = 800
        self.screen_height = 600
        self.bg_color = (0, 230, 230)
        self.ship_speed_factor = 0.25

        # Configurações dos projéteis
        self.bullet_speed_factor = 1
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3