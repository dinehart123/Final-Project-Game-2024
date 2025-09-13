import pygame

class spriteobject(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        pygame.sprite.Sprite.__init__(self)
        # self.x = x
        # self.y = y
        # self.width = width
        # self.height = height
        self.image = pygame.Surface((50, 50))
        self.image.fill((0, 255, 0))
        self.rect = self.image.get_rect(midbottom=(x, y))
        self.speed = 2

    def getX(self):
        return self.x
    
    def getY(self):
        return self.y

    def update(self, keys):
        if keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_d]:
            self.rect.x += self.speed
        if keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_s]:
            self.rect.y += self.speed

class Bullet(pygame.sprite.Sprite):
    def __init__(self, start_x, start_y, target_x, target_y):
        super().__init__()
        self.image = pygame.Surface((7, 7))  
        self.image.fill((0,0,0))
        self.rect = self.image.get_rect()
        self.rect.center = (start_x, start_y) 

        dx = target_x - start_x
        dy = target_y - start_y
        dist = max(1, pygame.math.Vector2(dx, dy).length())
        self.velocity = (dx / dist * 5, dy / dist * 5)  

    def update(self):
        self.rect.move_ip(self.velocity)