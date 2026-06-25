# Pong juego

import pygame
# Inicializar Pygame
pygame.init()
# Configuración de la pantalla

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")
# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
# Paletas
PADDLE_WIDTH, PADDLE_HEIGHT = 10, 100
class Paddle:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PADDLE_WIDTH, PADDLE_HEIGHT)

    def move(self, dy):
        self.rect.y += dy
        # Mantener la paleta dentro de la pantalla
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > HEIGHT:
            self.rect.bottom = HEIGHT

    def draw(self, screen):
        pygame.draw.rect(screen, WHITE, self.rect)
# Pelota
BALL_SIZE = 20
class Ball:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH // 2 - BALL_SIZE // 2, HEIGHT // 2 - BALL_SIZE // 2, BALL_SIZE, BALL_SIZE)
        self.dx = 5
        self.dy = 5

    def move(self):
        self.rect.x += self.dx
        self.rect.y += self.dy
        # Rebotar en las paredes
        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT:
            self.dy *= -1

    def draw(self, screen):
        pygame.draw.ellipse(screen, WHITE, self.rect)
# Crear paletas y pelota
left_paddle = Paddle(30, HEIGHT // 2 - PADDLE_HEIGHT // 2)
right_paddle = Paddle(WIDTH - 30 - PADDLE_WIDTH, HEIGHT //
2 - PADDLE_HEIGHT // 2)
ball = Ball()
# Bucle principal del juego
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    # Movimiento de las paletas
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        left_paddle.move(-5)
    if keys[pygame.K_s]:
        left_paddle.move(5)
    if keys[pygame.K_UP]:
        right_paddle.move(-5)
    if keys[pygame.K_DOWN]:
        right_paddle.move(5)
    # Mover la pelota
    ball.move()
    # Rebotar en las paletas
    if ball.rect.colliderect(left_paddle.rect) or ball.rect.colliderect(right_paddle.rect):
        ball.dx *= -1
    # Dibujar todo
    screen.fill(BLACK)
    left_paddle.draw(screen)
    right_paddle.draw(screen)
    ball.draw(screen)
    pygame.display.flip()
# Salir de Pygame
pygame.quit()