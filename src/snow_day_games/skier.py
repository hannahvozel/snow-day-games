import pygame

#initial setup
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snow Day: Skier")
clock = pygame.time.Clock()

#define the skiier
skier = pygame.Rect(WIDTH // 2, 150, 20, 40)
SPEED = 300  # pixels per second

running = True
while running:
    dt = clock.tick(60) / 1000  # seconds since last frame

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #move around with the arrow keys
    keys = pygame.key.get_pressed()
    direction = keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]
    skier.x += round(direction * SPEED * dt)
    skier.clamp_ip(screen.get_rect())  # stay on screen

    # Draw the snow, skier, and skis
    screen.fill((240, 248, 255))
    pygame.draw.rect(screen, (200, 30, 30), skier)
    pygame.draw.line(screen, (40, 40, 40), (skier.left, skier.bottom), (skier.left - 4, skier.bottom + 15), 4)
    pygame.draw.line(screen, (40, 40, 40), (skier.right, skier.bottom), (skier.right + 4, skier.bottom + 15), 4)

    pygame.display.flip()

pygame.quit()




