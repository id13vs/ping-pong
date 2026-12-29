import pygame
import pygame.sprite as sprite

pygame.init()

win_width = 700
win_height = 500
window = pygame.display.set_mode((win_width, win_height))
pygame.display.set_caption("Пинг-понг")

background = (200, 255, 255)
clock = pygame.time.Clock()
FPS = 60


class GameSprite(sprite.Sprite):
    def __init__(self, image, x, y, speed, width, height):
        super().__init__()
        self.speed = speed

        try:
            self.image = pygame.image.load(image).convert_alpha()
            self.image = pygame.transform.scale(self.image, (width, height))
        except (FileNotFoundError, pygame.error):
            self.image = pygame.Surface((width, height))
            self.image.fill((30, 100, 200))

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def reset(self):
        window.blit(self.image, self.rect)


class Player(GameSprite):
    def update_1(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_s]:
            self.rect.y += self.speed

        self.rect.y = max(0, min(self.rect.y, win_height - self.rect.height))

    def update_r(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed

        self.rect.y = max(0, min(self.rect.y, win_height - self.rect.height))


racket1 = Player("racket.png", 50, 200, 6, 20, 100)
racket2 = Player("racket.png", 630, 200, 6, 20, 100)

game = True

while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

    racket1.update_1()
    racket2.update_r()

    window.fill(background)
    racket1.reset()
    racket2.reset()

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
