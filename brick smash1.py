import pygame
pygame.init()

WIDTH=800
HEIGHT=600

screen=pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("The Brick Smash")

clock=pygame.time.Clock()

class Paddle:


    def __init__(self, x, y, width, height, speed):
        self.rect=pygame.Rect(x, y, width, height)
        self.speed=speed
        self.color="blue"

    def move(self, direction):

        if direction==-1:
            if self.rect.left > 0:
                self.rect.x -= self.speed

        if direction==1:
            if self.rect.right < WIDTH:
                self.rect.x += self.speed

        def draw(self, screen):
            pygame.draw.rect(screen, self.color, self.rect)



paddle=Paddle(350, 550, 100, 15, 10)

running=True

while running:

    clock.tick(60)

    screen.fill("black")

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    if event.type== pygame.KEYDOWN:
        if event.key==pygame.K_LEFT:
            paddle.move(-1)
        if event.key==pygame.K_RIGHT:
            paddle.move(1)

    pygame.display.update()

pygame.quit()
