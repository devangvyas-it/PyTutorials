import math, random, pygame

pygame.init()
W, H = 540, 960
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption(
    "Welcome 2027 | Python School"
)

clock = pygame.time.Clock()
particles, frame, running = [], 0, True

COLORS = [
    (255, 80, 80), (255, 210, 60),
    (80, 180, 255), (200, 100, 255),
    (80, 255, 180),
]

big = pygame.font.SysFont("arial", 110)
small = pygame.font.SysFont("arial", 34)
tag = pygame.font.SysFont("arial", 22)


def explode(x, y):
    c = random.choice(COLORS)
    for _ in range(100):
        a = random.uniform(0, math.tau)
        s = random.uniform(1, 6)
        particles.append((
            x, y,
            math.cos(a) * s, math.sin(a) * s,
            c, random.randint(45, 90),
            random.randint(2, 4),
        ))


def draw_text(text, font, color, y, glow=True):
    img = font.render(text, True, color)
    rect = img.get_rect(center=(W // 2, y))
    if glow:
        g = img.copy()
        g.set_alpha(35)
        for o in (2, 1):
            for dx, dy in (
                (-o, 0), (o, 0),
                (0, -o), (0, o),
            ):
                screen.blit(g, 
                            rect.move(dx, dy))
    screen.blit(img, rect)


while running:
    clock.tick(60)
    frame += 1
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    screen.fill((5, 5, 25))
    if frame % 35 == 0:
        explode(
            random.randint(70, W - 70),
            random.randint(90, H - 180),
        )

    alive = []
    for x, y, vx, vy, c, life, r in particles:
        x, y = x + vx, y + vy
        vx, vy, life = \
            vx * 0.99, vy + 0.045, life - 1
        if life > 0:
            dot = pygame.Surface(
                (12, 12), pygame.SRCALPHA
            )
            a = min(255, life * 4)
            pygame.draw.circle(dot, (*c, a), 
                               (6, 6), r)
            screen.blit(dot, (int(x) - 6, 
                              int(y) - 6))
            alive.append((x, y, 
                          vx, vy, c, life, r))
    particles = alive

    draw_text("WELCOME", small, 
              (255, 220, 120), H // 2 - 110)
    draw_text("2027", big, 
              (255, 255, 255), H // 2)
    draw_text("HAPPY NEW YEAR!", small, 
              (100, 220, 255), H // 2 + 110)
    draw_text("Python School", tag, 
              (180, 190, 220), H - 70, False)
    pygame.display.flip()

pygame.quit()
