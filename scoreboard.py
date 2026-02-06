import pygame # type: ignore

class ScoreBoard(pygame.sprite.Sprite):
    def __init__(self, score):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.score = score
        self.font = pygame.font.SysFont(None, 50)

    def draw(self, screen):
        text = self.font.render(str(self.score), False, "white")
        text_rectangle = text.get_rect()
        screen.blit(text, text_rectangle)

    def add_point(self):
        self.score += 1