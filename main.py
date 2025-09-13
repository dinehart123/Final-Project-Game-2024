import pygame
import sys

pygame.init()

# Set up the screen
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Shoot Sprite from Player")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Define a Player class
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50))  # Creating a simple square surface as the player image
        self.image.fill((0, 255, 0))  # Green color
        self.rect = self.image.get_rect()
        self.rect.center = (screen_width // 2, screen_height // 2)  # Start the player at the center of the screen

# Define a Bullet class
class Bullet(pygame.sprite.Sprite):
    def __init__(self, start_x, start_y, target_x, target_y):
        super().__init__()
        self.image = pygame.Surface((10, 10))  # Creating a simple square surface as the bullet image
        self.image.fill(RED)  # Red color
        self.rect = self.image.get_rect()
        self.rect.center = (start_x, start_y)  # Set the bullet's position to the player's position initially

        # Calculate the velocity vector from player position to target position
        dx = target_x - start_x
        dy = target_y - start_y
        dist = max(1, pygame.math.Vector2(dx, dy).length())
        self.velocity = (dx / dist * 5, dy / dist * 5)  # Set the bullet's velocity

    def update(self):
        # Move the bullet according to its velocity
        self.rect.move_ip(self.velocity)

# Create a player object
player = Player()

# Create sprite groups
all_sprites = pygame.sprite.Group()
bullets = pygame.sprite.Group()

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # When mouse is clicked, create a bullet at the player's position and shoot it towards the mouse position
            mouseX, mouseY = pygame.mouse.get_pos()
            bullet = Bullet(player.rect.centerx, player.rect.centery, mouseX, mouseY)
            all_sprites.add(bullet)
            bullets.add(bullet)

    # Clear the screen
    screen.fill(WHITE)

    # Handle player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.rect.x -= 5
    if keys[pygame.K_RIGHT]:
        player.rect.x += 5
    if keys[pygame.K_UP]:
        player.rect.y -= 5
    if keys[pygame.K_DOWN]:
        player.rect.y += 5

    # Update all sprites
    all_sprites.update()

    # Draw all sprites
    all_sprites.draw(screen)

    # Draw the player
    screen.blit(player.image, player.rect)

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    pygame.time.Clock().tick(60)

pygame.quit()
sys.exit()
