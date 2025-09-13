import pygame
import sys
from mygamecharacters import spriteobject

pygame.init()

screen_width = 1900
screen_height = 1000
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Farmed")
surface = pygame.Surface((100,100))
ground_surface = pygame.image.load("Sunny Land Collection Files/Packs/Environments/Ships Graveyard/PNG/underwater-preview.png").convert_alpha()

testwords = pygame.font.Font(None,50)
text_surface = testwords.render("Million Dollar Baby",True,"White")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()

sprites = pygame.sprite.Group()
# player_image = pygame.Surface((50, 50))
# player_image.fill(WHITE)
player_image = pygame.image.load("Sunny Land Collection Files/Packs/Characters/SunnyLand Enemies Pack/bear/walk/bear-walk3.png").convert_alpha()
player_image
player = spriteobject(100,100) 
enemy_image = pygame.image.load("Sunny Land Collection Files/Packs/Characters/SunnyLand Enemies Pack/pig/sprites/pig1.png").convert_alpha()
enemy = spriteobject(400,200)
# "Sunny Land Collection Files/Packs/Characters/SunnyLand Enemies Pack/bear/walk/bear-walk3.png"
player_speed = 5
sprites.add(player)
can_move =  True

bullets = pygame.sprite.Group()
circle_radius = 10
circle_color = (255, 0, 0)
circle_speed = 8
bullets = []


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouseX, mouseY = pygame.mouse.get_pos()
        bullet = Bullet(player.rect.centerx, player.rect.centery, mouseX, mouseY)
        all_sprites.add(bullet)
        bullets.add(bullet)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        player_image = pygame.transform.flip(player_image, True, False)
    if keys[pygame.K_d]:
        player_image = pygame.transform.flip(player_image, True, False)
    prev_player_pos = player.rect.topleft
    sprites.update(keys)
    sprites.draw(screen)

    screen.fill((255,0,0))
    screen.blit(ground_surface,(350,250))
    screen.blit(player_image, player)
    screen.blit(text_surface,(300,50))
    screen.blit(enemy_image,enemy)

    if pygame.sprite.spritecollide(player, [enemy], False):
        player.rect.topleft = prev_player_pos

    # for bullet in bullets:
    #     pygame.draw.circle(screen, circle_color, (bullet[0], bullet[1]), circle_radius)
    #     dx = bullet[2] - bullet[0]
    #     dy = bullet[3] - bullet[1]
    #     dist = max(1, pygame.math.Vector2(dx, dy).length())
    #     unit_dx, unit_dy = dx / dist, dy / dist
    #     bullet[0] += int(unit_dx * circle_speed)
    #     bullet[1] += int(unit_dy * circle_speed)

    # if pygame.sprite.collide_rect(player,enemy):
    #     can_move = False
    # if not(pygame.sprite.collide_rect(player,enemy)):
    #     can_move = True


    pygame.display.flip()
    pygame.display.update()

    clock.tick(60)


