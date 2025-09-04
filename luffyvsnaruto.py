import pygame, pyautogui

# Init pygame
pygame.font.init()
pygame.mixer.init()
WIDTH, HEIGHT = pyautogui.size()

warzone = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Naruto vs Luffy - War of Humanity")

# ship dimensions (dynamic)
sw, sh = WIDTH // 16, HEIGHT // 9

# Load images (upright, no sideways rotation)
bg = pygame.transform.scale(pygame.image.load("konoha.jpg"), (WIDTH, HEIGHT))
sp1 = pygame.transform.scale(pygame.image.load("Naruto.webp"), (sw, sh))   # Naruto ship
sp2 = pygame.transform.scale(pygame.image.load("luffy.jpg"), (sw, sh))    # Luffy ship

# Events
YELLOW_HIT = pygame.USEREVENT + 1
RED_HIT = pygame.USEREVENT + 2

# Fonts
font = pygame.font.SysFont("comicsense", 30)
gameoverfont = pygame.font.SysFont("comicsense", 70)

# Border
BORDER = pygame.Rect(WIDTH // 2 - 10, 0, 20, HEIGHT)


# Bullet Class
class Bullet:
    def __init__(self, x, y, width, height, color, velocity):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.velocity = velocity

    def move(self):
        self.rect.x += self.velocity   # horizontal bullets

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)


# Movements
def red_movement(key_pressed, red):
    if key_pressed[pygame.K_a] and red.x > 0:
        red.x -= 5
    if key_pressed[pygame.K_d] and red.x + red.width < BORDER.x:
        red.x += 5
    if key_pressed[pygame.K_w] and red.y > 0:
        red.y -= 5
    if key_pressed[pygame.K_s] and red.y + red.height < HEIGHT:
        red.y += 5


def yellow_movement(key_pressed, yellow):
    if key_pressed[pygame.K_j] and yellow.x > BORDER.x + BORDER.width:
        yellow.x -= 5
    if key_pressed[pygame.K_l] and yellow.x + yellow.width < WIDTH:
        yellow.x += 5
    if key_pressed[pygame.K_i] and yellow.y > 0:
        yellow.y -= 5
    if key_pressed[pygame.K_k] and yellow.y + yellow.height < HEIGHT:
        yellow.y += 5


# Bullets handling
def handy_bullets(red, yellow, red_bullets, yellow_bullets):
    for bullet in red_bullets[:]:
        bullet.move()
        if bullet.rect.colliderect(yellow):
            pygame.event.post(pygame.event.Event(YELLOW_HIT))
            red_bullets.remove(bullet)
        elif bullet.rect.x > WIDTH:
            red_bullets.remove(bullet)

    for bullet in yellow_bullets[:]:
        bullet.move()
        if bullet.rect.colliderect(red):
            pygame.event.post(pygame.event.Event(RED_HIT))
            yellow_bullets.remove(bullet)
        elif bullet.rect.x < 0:
            yellow_bullets.remove(bullet)


# Display
def display_window(red, yellow, red_bullets, yellow_bullets, red_health, yellow_health, winner):
    warzone.blit(bg, (0, 0))
    warzone.blit(sp1, (red.x, red.y))
    warzone.blit(sp2, (yellow.x, yellow.y))
    pygame.draw.rect(warzone, "red", BORDER)

    # Draw bullets
    for bullet in red_bullets:
        bullet.draw(warzone)
    for bullet in yellow_bullets:
        bullet.draw(warzone)

    # Health display
    red_text = font.render("Naruto Health = " + str(red_health), True, "green")
    yellow_text = font.render("Luffy Health = " + str(yellow_health), True, "green")
    warzone.blit(red_text, (20, 20))
    warzone.blit(yellow_text, (WIDTH - 250, 20))

    # Winner
    if winner != "":
        winner_text = gameoverfont.render(winner, True, "orange")
        warzone.blit(winner_text, (WIDTH // 3, HEIGHT // 2))

    pygame.display.update()


# Main game loop
def main():
    red = pygame.Rect(100, HEIGHT // 2, sw, sh)
    yellow = pygame.Rect(WIDTH - 200, HEIGHT // 2, sw, sh)

    red_bullets = []
    yellow_bullets = []
    red_health = 10
    yellow_health = 10

    run = True
    winner = ""

    while run:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                run = False
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_e:  # Naruto fires
                    bullet = Bullet(red.x + red.width, red.y + red.height // 2, 20, 5, "red", 10)
                    red_bullets.append(bullet)
                if e.key == pygame.K_u:  # Luffy fires
                    bullet = Bullet(yellow.x, yellow.y + yellow.height // 2, 20, 5, "yellow", -10)
                    yellow_bullets.append(bullet)
            if e.type == RED_HIT:
                red_health -= 1
            if e.type == YELLOW_HIT:
                yellow_health -= 1

        if red_health < 1:
            winner = "Luffy Wins!"
            run = False
        if yellow_health < 1:
            winner = "Naruto Wins!"
            run = False

        key_pressed = pygame.key.get_pressed()
        red_movement(key_pressed, red)
        yellow_movement(key_pressed, yellow)
        handy_bullets(red, yellow, red_bullets, yellow_bullets)
        display_window(red, yellow, red_bullets, yellow_bullets, red_health, yellow_health, winner)

    # Show winner screen until quit
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                return
        display_window(red, yellow, red_bullets, yellow_bullets, red_health, yellow_health, winner)


main()
