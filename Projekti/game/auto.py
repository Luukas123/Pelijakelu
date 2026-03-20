import random
import sys
import pygame

WIDTH, HEIGHT = 540, 800
FPS = 60
TITLE = "MUMMOT LYTTYYN!!!"

ROAD_WIDTH = 336
ROAD_X = (WIDTH - ROAD_WIDTH) // 2
ROAD_CENTER = WIDTH // 2
LANE_COUNT = 3
LANE_WIDTH = ROAD_WIDTH // LANE_COUNT

PLAYER_SPEED = 7
START_WORLD_SPEED = 6
MAX_WORLD_SPEED = 16
SPEED_INCREASE_EVERY = 8

BG_GRASS_1 = (74, 156, 74)
BG_GRASS_2 = (64, 142, 64)
ROAD_COLOR = (76, 76, 84)
ROAD_EDGE = (210, 210, 220)
LANE_MARK = (245, 233, 120)
WHITE = (255, 255, 255)
BLACK = (18, 18, 22)
RED = (220, 72, 72)
CYAN = (90, 245, 255)
DARK_RED = (148, 48, 48)
BLUE = (82, 148, 255)
DARK_BLUE = (38, 88, 186)
WINDOW = (176, 232, 255)
GRAY = (176, 176, 184)
DARK_GRAY = (100, 100, 110)
SKIN = (246, 207, 174)
COAT = (170, 90, 184)
COAT_DARK = (122, 58, 136)
WOOD = (124, 90, 52)
YELLOW = (255, 230, 120)


def draw_text(surface, text, font, color, x, y, center=False):
    img = font.render(text, False, color)
    rect = img.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    surface.blit(img, rect)


def clamp(value, low, high):
    return max(low, min(high, value))


def px_rect(surface, color, x, y, w, h):
    pygame.draw.rect(surface, color, (int(x), int(y), int(w), int(h)))


def px_outline(surface, color, x, y, w, h, t=2):
    pygame.draw.rect(surface, color, (int(x), int(y), int(w), int(h)), int(t))


class PlayerCar:
    def __init__(self):
        self.width = 60
        self.height = 108
        self.rect = pygame.Rect(ROAD_CENTER - self.width // 2, HEIGHT - 170, self.width, self.height)

    def update(self, keys):
        move_x = 0
        move_y = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            move_x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            move_x += PLAYER_SPEED
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            move_y -= int(PLAYER_SPEED * 0.55)
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            move_y += int(PLAYER_SPEED * 0.55)

        self.rect.x += move_x
        self.rect.y += move_y
        self.rect.x = clamp(self.rect.x, ROAD_X + 10, ROAD_X + ROAD_WIDTH - self.rect.width - 10)
        self.rect.y = clamp(self.rect.y, HEIGHT - 250, HEIGHT - 90 - self.rect.height)

    def draw(self, surface):
        x, y, w, h = self.rect
        px_rect(surface, (20, 20, 20), x + 8, y + h - 4, w - 16, 8)
        px_rect(surface, DARK_BLUE, x + 4, y + 8, w - 8, h - 16)
        px_rect(surface, BLUE, x + 8, y + 12, w - 16, h - 24)
        px_rect(surface, DARK_BLUE, x + 12, y + 12, w - 24, 12)
        px_rect(surface, DARK_BLUE, x + 12, y + h - 28, w - 24, 12)
        px_rect(surface, BLACK, x + 14, y + 24, w - 28, 16)
        px_rect(surface, WINDOW, x + 18, y + 24, w - 36, 12)
        px_rect(surface, BLACK, x + 14, y + 48, w - 28, 20)
        px_rect(surface, WINDOW, x + 18, y + 52, w - 36, 12)
        px_rect(surface, YELLOW, x + 10, y + 14, 8, 8)
        px_rect(surface, YELLOW, x + w - 18, y + 14, 8, 8)
        px_rect(surface, RED, x + 12, y + h - 22, 8, 8)
        px_rect(surface, RED, x + w - 20, y + h - 22, 8, 8)
        px_rect(surface, BLACK, x, y + 18, 8, 18)
        px_rect(surface, BLACK, x, y + h - 36, 8, 18)
        px_rect(surface, BLACK, x + w - 8, y + 18, 8, 18)
        px_rect(surface, BLACK, x + w - 8, y + h - 36, 8, 18)
        px_outline(surface, BLACK, x + 8, y + 12, w - 16, h - 24, 4)


class Grandma:
    def __init__(self, lane, y, speed):
        self.w = 52
        self.h = 92
        self.lane = lane
        self.x = ROAD_X + lane * LANE_WIDTH + (LANE_WIDTH - self.w) // 2
        self.y = y
        self.speed = speed
        self.step_timer = random.randint(8, 14)
        self.step_dir = 1
        self.rect = pygame.Rect(int(self.x), int(self.y), self.w, self.h)

    def update(self, world_speed):
        self.y += self.speed + world_speed * 0.45
        self.step_timer -= 1
        if self.step_timer <= 0:
            self.x += self.step_dir * 2
            self.step_dir *= -1
            self.step_timer = random.randint(8, 14)

        lane_left = ROAD_X + self.lane * LANE_WIDTH + 8
        lane_right = ROAD_X + (self.lane + 1) * LANE_WIDTH - self.w - 8
        self.x = clamp(self.x, lane_left, lane_right)
        self.rect.topleft = (int(self.x), int(self.y))

    def draw(self, surface):
        x, y, w, h = self.rect
        px_rect(surface, (20, 20, 20), x + 8, y + h - 6, w - 16, 10)
        px_rect(surface, DARK_GRAY, x + 16, y + 0, 20, 8)
        px_rect(surface, GRAY, x + 12, y + 8, 28, 10)
        px_rect(surface, SKIN, x + 14, y + 18, 24, 18)
        px_outline(surface, BLACK, x + 14, y + 18, 24, 18, 2)
        px_rect(surface, BLACK, x + 17, y + 24, 6, 4)
        px_rect(surface, BLACK, x + 29, y + 24, 6, 4)
        px_rect(surface, BLACK, x + 23, y + 25, 6, 2)
        px_rect(surface, COAT_DARK, x + 12, y + 36, 28, 10)
        px_rect(surface, COAT, x + 8, y + 46, 36, 28)
        px_outline(surface, BLACK, x + 8, y + 46, 36, 28, 2)
        px_rect(surface, WHITE, x + 21, y + 42, 10, 28)
        px_rect(surface, SKIN, x + 2, y + 50, 10, 8)
        px_rect(surface, SKIN, x + 40, y + 50, 10, 8)
        px_rect(surface, DARK_RED, x + 0, y + 58, 12, 12)
        px_outline(surface, BLACK, x + 0, y + 58, 12, 12, 2)
        px_rect(surface, BLACK, x + 16, y + 74, 8, 14)
        px_rect(surface, BLACK, x + 28, y + 74, 8, 14)
        px_rect(surface, WOOD, x + 44, y + 50, 4, 38)
        px_rect(surface, WOOD, x + 40, y + 84, 8, 4)


class TorpedoPickup:
    def __init__(self, lane, y):
        self.w = 20
        self.h = 20
        self.x = ROAD_X + lane * LANE_WIDTH + (LANE_WIDTH - self.w)//2
        self.y = y
        self.rect = pygame.Rect(self.x, self.y, self.w, self.h)

    def update(self, world_speed):
        self.y += world_speed
        self.rect.y = int(self.y)

    def draw(self, surface):
        px_rect(surface, CYAN, self.rect.x, self.rect.y, self.w, self.h)
        px_outline(surface, WHITE, self.rect.x, self.rect.y, self.w, self.h, 2)


class Torpedo:
    def __init__(self, x, y):
        self.w = 12
        self.h = 28
        self.speed = 14
        self.rect = pygame.Rect(x - self.w // 2, y, self.w, self.h)

    def update(self):
        self.rect.y -= self.speed

    def draw(self, surface):
        x, y, w, h = self.rect
        px_rect(surface, CYAN, x, y, w, h)
        px_rect(surface, WHITE, x + 2, y + 4, w - 4, 8)
        px_rect(surface, RED, x + 2, y + h - 6, w - 4, 4)
        px_outline(surface, BLACK, x, y, w, h, 2)


class Particle:
    def __init__(self, x, y):
        self.x = x + random.randint(-18, 18)
        self.y = y + random.randint(-18, 18)
        self.vx = random.choice([-4, -3, -2, 2, 3, 4])
        self.vy = random.randint(-5, 3)
        self.life = random.randint(14, 24)
        self.size = random.choice([4, 6, 8])
        self.color = random.choice([RED, YELLOW, WHITE])

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 1
        self.life -= 1

    def draw(self, surface):
        if self.life > 0:
            px_rect(surface, self.color, self.x, self.y, self.size, self.size)


class WideGrandma(Grandma):
    def __init__(self, lane, y, speed):
        super().__init__(lane, y, speed)
        self.w = LANE_WIDTH * 2 - 10
        self.x = ROAD_X + lane * LANE_WIDTH + 5
        self.rect = pygame.Rect(int(self.x), int(self.y), self.w, self.h)

    def draw(self, surface):
        super().draw(surface)
        x, y, w, h = self.rect

        cat_x = x + w - 24
        cat_y = y + 30

        px_rect(surface, (200, 200, 200), cat_x, cat_y, 16, 12)
        px_rect(surface, (180, 180, 180), cat_x+2, cat_y-6, 12, 8)
        px_rect(surface, BLACK, cat_x+4, cat_y-2, 2, 2)
        px_rect(surface, BLACK, cat_x+10, cat_y-2, 2, 2)


        leash_start_x = x + 40
        leash_start_y = y + 50
        leash_end_x = cat_x + 4
        leash_end_y = cat_y + 2

        pygame.draw.line(surface, (120, 80, 40), (leash_start_x, leash_start_y), (leash_end_x, leash_end_y), 3)


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()

        self.font_small = pygame.font.SysFont("consolas", 22, bold=True)
        self.font_medium = pygame.font.SysFont("consolas", 32, bold=True)
        self.font_big = pygame.font.SysFont("consolas", 56, bold=True)

        self.start_button = pygame.Rect(WIDTH // 2 - 120, 460, 240, 70)
        self.controls_button = pygame.Rect(WIDTH // 2 - 120, 550, 240, 60)
        self.menu_preview_offset = 0
        self.best_score = 0
        self.state = "menu"
        self.reset_game()

    def reset_game(self):
        self.player = PlayerCar()
        self.grandmas = []
        self.particles = []
        self.torpedoes = []
        self.pickups = []
        self.torpedoes_left = 3
        self.road_offset = 0
        self.score = 0
        self.world_speed = START_WORLD_SPEED
        self.game_over = False
        self.start_ticks = pygame.time.get_ticks()
        self.spawn_counter = 0
        self.spawn_every = 42
        self.last_lane = -1

        self.spawn_specific(0, 60)
        self.spawn_specific(1, -200)

    def spawn_specific(self, lane, y):
        speed = self.world_speed + random.uniform(1.2, 2.4)
        self.grandmas.append(Grandma(lane, y, speed))
        self.last_lane = lane

    def spawn_pickup(self):
        if random.random() < 0.15:
            lane = random.randint(0,2)
            self.pickups.append(TorpedoPickup(lane, -60))

    def spawn_grandma(self):
        lanes = [0, 1, 2]
        random.shuffle(lanes)

        chosen_lane = lanes[0]
        for lane in lanes:
            if lane != self.last_lane:
                chosen_lane = lane
                break


        if random.random() < 0.2 and chosen_lane < 2:
            g = WideGrandma(chosen_lane, -110, self.world_speed + random.uniform(1.2, 2.4))
            self.grandmas.append(g)
            self.last_lane = chosen_lane
        else:
            self.spawn_specific(chosen_lane, -110)

    def update_difficulty(self):
        elapsed = (pygame.time.get_ticks() - self.start_ticks) / 1000.0
        steps = int(elapsed // SPEED_INCREASE_EVERY)
        self.world_speed = min(MAX_WORLD_SPEED, START_WORLD_SPEED + steps)
        self.spawn_every = max(18, 42 - steps * 3)

    def fire_torpedo(self):
        if self.game_over or self.torpedoes_left <= 0:
            return
        torpedo_x = self.player.rect.centerx
        torpedo_y = self.player.rect.top - 10
        self.torpedoes.append(Torpedo(torpedo_x, torpedo_y))
        self.torpedoes_left -= 1

    def update_game(self):
        keys = pygame.key.get_pressed()
        if not self.game_over:
            self.player.update(keys)
            self.update_difficulty()
            self.road_offset = (self.road_offset + self.world_speed) % 64

            self.spawn_counter += 1
            if self.spawn_counter >= self.spawn_every:
                self.spawn_counter = 0
                self.spawn_grandma()
                self.spawn_pickup()

            for grandma in self.grandmas:
                grandma.update(self.world_speed)

            for pickup in self.pickups[:]:
                pickup.update(self.world_speed)
                if pickup.rect.top > HEIGHT:
                    self.pickups.remove(pickup)

            for pickup in self.pickups[:]:
                if self.player.rect.colliderect(pickup.rect):
                    self.torpedoes_left = min(5, self.torpedoes_left + 1)
                    self.pickups.remove(pickup)

            for torpedo in self.torpedoes[:]:
                torpedo.update()
                if torpedo.rect.bottom < 0:
                    self.torpedoes.remove(torpedo)

            for torpedo in self.torpedoes[:]:
                hit_target = None
                for grandma in self.grandmas:
                    if torpedo.rect.colliderect(grandma.rect):
                        hit_target = grandma
                        break
                if hit_target is not None:
                    if torpedo in self.torpedoes:
                        self.torpedoes.remove(torpedo)
                    if hit_target in self.grandmas:
                        self.grandmas.remove(hit_target)
                    for _ in range(10):
                        self.particles.append(Particle(hit_target.rect.centerx, hit_target.rect.centery))

            alive = []
            for grandma in self.grandmas:
                if grandma.rect.top > HEIGHT:
                    self.score += 1
                else:
                    alive.append(grandma)
            self.grandmas = alive

            for grandma in self.grandmas:
                if self.player.rect.colliderect(grandma.rect.inflate(-8, -8)):
                    self.game_over = True
                    self.best_score = max(self.best_score, self.score)
                    for _ in range(26):
                        self.particles.append(Particle(self.player.rect.centerx, self.player.rect.centery))
                    break

        for p in self.particles[:]:
            p.update()
            if p.life <= 0:
                self.particles.remove(p)

    def draw_checker_grass(self):
        tile = 32
        for y in range(0, HEIGHT, tile):
            for x in range(0, WIDTH, tile):
                color = BG_GRASS_1 if ((x // tile) + (y // tile)) % 2 == 0 else BG_GRASS_2
                px_rect(self.screen, color, x, y, tile, tile)

        offset = int(self.road_offset * 0.5)
        for y in range(-40, HEIGHT + 40, 120):
            yy = (y + offset) % (HEIGHT + 80) - 40
            px_rect(self.screen, (106, 78, 52), 44, yy + 16, 8, 16)
            px_rect(self.screen, (42, 126, 48), 32, yy, 32, 24)
            px_rect(self.screen, (106, 78, 52), WIDTH - 52, yy + 16, 8, 16)
            px_rect(self.screen, (42, 126, 48), WIDTH - 64, yy, 32, 24)

    def draw_road(self):
        px_rect(self.screen, ROAD_COLOR, ROAD_X, 0, ROAD_WIDTH, HEIGHT)
        px_rect(self.screen, ROAD_EDGE, ROAD_X, 0, 4, HEIGHT)
        px_rect(self.screen, ROAD_EDGE, ROAD_X + ROAD_WIDTH - 4, 0, 4, HEIGHT)
        for lane in range(1, LANE_COUNT):
            x = ROAD_X + lane * LANE_WIDTH - 4
            for y in range(-64, HEIGHT + 64, 64):
                yy = y + int(self.road_offset)
                px_rect(self.screen, LANE_MARK, x, yy, 8, 36)

    def draw_ui_panel(self, x, y, w, h):
        px_rect(self.screen, (30, 30, 40), x, y, w, h)
        px_outline(self.screen, WHITE, x, y, w, h, 4)

    def draw_game_ui(self):
        self.draw_ui_panel(14, 14, 210, 140)
        draw_text(self.screen, f"PISTEET {self.score}", self.font_small, WHITE, 26, 24)
        draw_text(self.screen, f"ENNÄTYS {self.best_score}", self.font_small, WHITE, 26, 54)
        draw_text(self.screen, f"MUMMOJA {len(self.grandmas)}", self.font_small, WHITE, 26, 84)
        draw_text(self.screen, f"TORPEDOT {self.torpedoes_left}/5", self.font_small, WHITE, 26, 114)

        self.draw_ui_panel(WIDTH - 154, 14, 140, 52)
        draw_text(self.screen, f"NOPEUS {self.world_speed}", self.font_small, WHITE, WIDTH - 144, 28)

        if self.game_over:
            self.draw_ui_panel(WIDTH // 2 - 240, HEIGHT // 2 - 180, 480, 320)
            draw_text(self.screen, "KOLARI!", self.font_big, RED, WIDTH // 2, HEIGHT // 2 - 100, center=True)
            draw_text(self.screen, f"TULOS {self.score}", self.font_medium, WHITE, WIDTH // 2, HEIGHT // 2 - 30, center=True)
            draw_text(self.screen, f"ENNÄTYS {self.best_score}", self.font_medium, WHITE, WIDTH // 2, HEIGHT // 2 + 10, center=True)
            draw_text(self.screen, "R = UUSI PELI", self.font_small, WHITE, WIDTH // 2, HEIGHT // 2 + 80, center=True)
            draw_text(self.screen, "ESC = MENU", self.font_small, WHITE, WIDTH // 2, HEIGHT // 2 + 120, center=True)
        elif pygame.time.get_ticks() - self.start_ticks < 3500:
            self.draw_ui_panel(WIDTH // 2 - 200, HEIGHT - 88, 400, 62)
            draw_text(self.screen, "NUOLET TAI WASD = LIIKU", self.font_small, WHITE, WIDTH // 2, HEIGHT - 64, center=True)
            draw_text(self.screen, "VÄISTELE MUMMOJA", self.font_small, WHITE, WIDTH // 2, HEIGHT - 38, center=True)

    def draw_game(self):
        self.draw_checker_grass()
        self.draw_road()
        for pickup in self.pickups:
            pickup.draw(self.screen)
        for grandma in self.grandmas:
            grandma.draw(self.screen)
        self.player.draw(self.screen)
        for torpedo in self.torpedoes:
            torpedo.draw(self.screen)
        for p in self.particles:
            p.draw(self.screen)
        self.draw_game_ui()

    def draw_controls(self):
        self.screen.fill((20, 20, 30))

        tile = 32
        for y in range(0, HEIGHT, tile):
            for x in range(0, WIDTH, tile):
                color = BG_GRASS_1 if ((x // tile) + (y // tile)) % 2 == 0 else BG_GRASS_2
                px_rect(self.screen, color, x, y, tile, tile)
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 140))
        self.screen.blit(overlay, (0, 0))

        self.draw_ui_panel(40, 100, WIDTH - 80, 520)
        draw_text(self.screen, "KONTROLLIT", self.font_big, WHITE, WIDTH // 2, 180, center=True)
        draw_text(self.screen, "NUOLET / WASD = LIIKU", self.font_medium, WHITE, WIDTH // 2, 280, center=True)
        draw_text(self.screen, "SPACE = AMMU TORPEDO", self.font_medium, WHITE, WIDTH // 2, 340, center=True)
        draw_text(self.screen, "R = UUSI PELI", self.font_medium, WHITE, WIDTH // 2, 400, center=True)
        draw_text(self.screen, "ESC = TAKAISIN MENUUN", self.font_medium, WHITE, WIDTH // 2, 460, center=True)

    def draw_menu(self):
        self.menu_preview_offset = (self.menu_preview_offset + 3) % 64
        self.screen.fill((20, 20, 30))

        tile = 32
        for y in range(0, HEIGHT, tile):
            for x in range(0, WIDTH, tile):
                color = BG_GRASS_1 if ((x // tile) + (y // tile)) % 2 == 0 else BG_GRASS_2
                px_rect(self.screen, color, x, y, tile, tile)
        px_rect(self.screen, ROAD_COLOR, ROAD_X, 0, ROAD_WIDTH, HEIGHT)
        for lane in range(1, LANE_COUNT):
            x = ROAD_X + lane * LANE_WIDTH - 4
            for y in range(-64, HEIGHT + 64, 64):
                yy = y + self.menu_preview_offset
                px_rect(self.screen, LANE_MARK, x, yy, 8, 36)

        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        self.screen.blit(overlay, (0, 0))

        self.draw_ui_panel(10, 70, WIDTH - 20, 600)

        draw_text(self.screen, "MUMMOT", self.font_big, WHITE, WIDTH // 2, 170, center=True)
        draw_text(self.screen, "LYTTYYN", self.font_big, RED, WIDTH // 2, 240, center=True)

        draw_text(self.screen, "Väistele mummoja niin kauan kuin pystyt", self.font_small, WHITE, WIDTH // 2, 310, center=True)
        draw_text(self.screen, "Nopeus kasvaa, pisteet nousevat", self.font_small, WHITE, WIDTH // 2, 340, center=True)

        draw_text(self.screen, "VARO!", self.font_medium, RED, WIDTH // 2, 390, center=True)
        draw_text(self.screen, "Kissa-mummot vievät 2 kaistaa", self.font_small, WHITE, WIDTH // 2, 420, center=True)
        draw_text(self.screen, "ja ovat paljon vaarallisempia", self.font_small, WHITE, WIDTH // 2, 445, center=True)

        
        mouse_pos = pygame.mouse.get_pos()
        hovered = self.start_button.collidepoint(mouse_pos)
        button_color = BLUE if not hovered else (108, 168, 255)
        px_rect(self.screen, button_color, self.start_button.x, self.start_button.y, self.start_button.w, self.start_button.h)
        px_outline(self.screen, WHITE, self.start_button.x, self.start_button.y, self.start_button.w, self.start_button.h, 4)
        draw_text(self.screen, "START GAME", self.font_medium, WHITE, self.start_button.centerx, self.start_button.centery, center=True)

        mouse_pos = pygame.mouse.get_pos()
        controls_hovered = self.controls_button.collidepoint(mouse_pos)
        controls_color = DARK_GRAY if not controls_hovered else (130, 130, 140)
        px_rect(self.screen, controls_color, self.controls_button.x, self.controls_button.y, self.controls_button.w, self.controls_button.h)
        px_outline(self.screen, WHITE, self.controls_button.x, self.controls_button.y, self.controls_button.w, self.controls_button.h, 3)
        draw_text(self.screen, "KONTROLLIT", self.font_small, WHITE, self.controls_button.centerx, self.controls_button.centery, center=True)

        draw_text(self.screen, "ESC = LOPETA", self.font_small, WHITE, WIDTH // 2, 640, center=True)

    def run(self):
        while True:
            self.clock.tick(FPS)
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if self.state == "menu":
                    if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()
                    if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                        if self.start_button.collidepoint(e.pos):
                            self.reset_game()
                            self.state = "game"
                        elif self.controls_button.collidepoint(e.pos):
                            self.state = "controls"

                elif self.state == "controls":
                    if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                        self.state = "menu"
                    if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                        self.state = "menu"

                elif self.state == "game":
                    if e.type == pygame.KEYDOWN:
                        if e.key == pygame.K_ESCAPE:
                            self.state = "menu"
                        elif e.key == pygame.K_r and self.game_over:
                            self.reset_game()
                        elif e.key == pygame.K_SPACE and not self.game_over:
                            self.fire_torpedo()

            if self.state == "menu":
                self.draw_menu()
            elif self.state == "controls":
                self.draw_controls()
            else:
                self.update_game()
                self.draw_game()

            pygame.display.flip()


if __name__ == "__main__":
    Game().run()
