import pygame
import sys

pygame.init()

screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Smooth Sprite Movement")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()

player_image = pygame.Surface((50, 50))
player_image.fill(BLACK)
player_rect = player_image.get_rect(center=(screen_width // 2, screen_height // 2))
player_speed = 200

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    dt = clock.tick(60) / 1000.0

    keys = pygame.key.get_pressed()
    player_rect.x += player_speed * dt if keys[pygame.K_d] else 0
    player_rect.x -= player_speed * dt if keys[pygame.K_a] else 0
    player_rect.y += player_speed * dt if keys[pygame.K_s] else 0
    player_rect.y -= player_speed * dt if keys[pygame.K_w] else 0

    screen.fill(WHITE)
    screen.blit(player_image, player_rect)

    pygame.display.flip()

pygame.quit()
sys.exit()
