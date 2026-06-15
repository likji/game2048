"""
2048 Game - Python + Pygame
"""
import pygame
import random
import sys
import math

# Initialize pygame
pygame.init()

# Constants
GRID_SIZE = 4
TILE_SIZE = 100
TILE_MARGIN = 10
SIDEBAR_WIDTH = 200
WIDTH = GRID_SIZE * TILE_SIZE + (GRID_SIZE + 1) * TILE_MARGIN + SIDEBAR_WIDTH
HEIGHT = GRID_SIZE * TILE_SIZE + (GRID_SIZE + 1) * TILE_MARGIN + 60  # extra for header
HEADER_HEIGHT = 60

# Colors
BACKGROUND = (187, 173, 160)
EMPTY_TILE = (205, 193, 180)
TILE_COLORS = {
    0:    (205, 193, 180),
    2:    (238, 228, 218),
    4:    (237, 224, 200),
    8:    (242, 177, 121),
    16:   (245, 149, 99),
    32:   (246, 124, 95),
    64:   (246, 94, 59),
    128:  (237, 207, 114),
    256:  (237, 204, 97),
    512:  (237, 200, 80),
    1024: (237, 197, 63),
    2048: (237, 194, 46),
}
TEXT_DARK = (119, 110, 101)
TEXT_LIGHT = (255, 255, 255)
SIDEBAR_BG = (250, 248, 239)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
OVERLAY_BG = (250, 248, 239, 200)
BUTTON_COLOR = (143, 122, 102)
BUTTON_HOVER = (163, 142, 122)

FONT_NAME = None  # default font


class Game2048:
    def __init__(self):
        self.grid = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
        self.score = 0
        self.best_score = 0
        self.game_over = False
        self.won = False
        self.keep_playing = False
        self.add_random_tile()
        self.add_random_tile()

    def add_random_tile(self):
        empty = [(r, c) for r in range(GRID_SIZE) for c in range(GRID_SIZE) if self.grid[r][c] == 0]
        if empty:
            r, c = random.choice(empty)
            self.grid[r][c] = 2 if random.random() < 0.9 else 4

    def slide_row(self, row):
        """Slide a single row to the left, return (new_row, gained_score)"""
        # Remove zeros
        new_row = [x for x in row if x != 0]
        gained = 0
        i = 0
        while i < len(new_row) - 1:
            if new_row[i] == new_row[i + 1]:
                new_row[i] *= 2
                gained += new_row[i]
                if new_row[i] == 2048:
                    self.won = True
                new_row.pop(i + 1)
            i += 1
        # Pad with zeros
        new_row += [0] * (GRID_SIZE - len(new_row))
        return new_row, gained

    def move_left(self):
        moved = False
        total_gained = 0
        for r in range(GRID_SIZE):
            new_row, gained = self.slide_row(self.grid[r])
            if new_row != self.grid[r]:
                moved = True
            self.grid[r] = new_row
            total_gained += gained
        self.score += total_gained
        if moved:
            self.add_random_tile()
            self.check_game_over()
        return moved

    def move_right(self):
        moved = False
        total_gained = 0
        for r in range(GRID_SIZE):
            reversed_row = self.grid[r][::-1]
            new_row, gained = self.slide_row(reversed_row)
            new_row = new_row[::-1]
            if new_row != self.grid[r]:
                moved = True
            self.grid[r] = new_row
            total_gained += gained
        self.score += total_gained
        if moved:
            self.add_random_tile()
            self.check_game_over()
        return moved

    def move_up(self):
        moved = False
        total_gained = 0
        for c in range(GRID_SIZE):
            col = [self.grid[r][c] for r in range(GRID_SIZE)]
            new_col, gained = self.slide_row(col)
            if new_col != [self.grid[r][c] for r in range(GRID_SIZE)]:
                moved = True
            for r in range(GRID_SIZE):
                self.grid[r][c] = new_col[r]
            total_gained += gained
        self.score += total_gained
        if moved:
            self.add_random_tile()
            self.check_game_over()
        return moved

    def move_down(self):
        moved = False
        total_gained = 0
        for c in range(GRID_SIZE):
            col = [self.grid[r][c] for r in range(GRID_SIZE - 1, -1, -1)]
            new_col, gained = self.slide_row(col)
            new_col = new_col[::-1]
            original = [self.grid[r][c] for r in range(GRID_SIZE)]
            if new_col != original:
                moved = True
            for r in range(GRID_SIZE):
                self.grid[r][c] = new_col[r]
            total_gained += gained
        self.score += total_gained
        if moved:
            self.add_random_tile()
            self.check_game_over()
        return moved

    def check_game_over(self):
        # Check for empty cells
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                if self.grid[r][c] == 0:
                    return
        # Check for possible merges
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                val = self.grid[r][c]
                if c < GRID_SIZE - 1 and self.grid[r][c + 1] == val:
                    return
                if r < GRID_SIZE - 1 and self.grid[r + 1][c] == val:
                    return
        self.game_over = True

    def reset(self):
        self.__init__()


def get_tile_color(value):
    if value in TILE_COLORS:
        return TILE_COLORS[value]
    return (60, 50, 40)  # for values > 2048


def get_text_color(value):
    if value <= 4:
        return TEXT_DARK
    return TEXT_LIGHT


def draw_rounded_rect(surface, color, rect, radius=8):
    pygame.draw.rect(surface, color, rect, border_radius=radius)


def render_game(screen, game, font_large, font_medium, font_small):
    screen.fill(BACKGROUND)

    # Draw header area
    grid_area_width = GRID_SIZE * TILE_SIZE + (GRID_SIZE + 1) * TILE_MARGIN

    # Title
    title_surf = font_large.render("2048", True, TEXT_DARK)
    screen.blit(title_surf, (TILE_MARGIN, 10))

    # Score boxes in sidebar
    sidebar_x = grid_area_width + TILE_MARGIN

    # Score box
    score_rect = pygame.Rect(sidebar_x, 10, SIDEBAR_WIDTH - TILE_MARGIN * 2, 50)
    draw_rounded_rect(screen, BUTTON_COLOR, score_rect)
    score_label = font_small.render("SCORE", True, (230, 220, 210))
    screen.blit(score_label, (score_rect.centerx - score_label.get_width() // 2, 15))
    score_val = font_medium.render(str(game.score), True, WHITE)
    screen.blit(score_val, (score_rect.centerx - score_val.get_width() // 2, 33))

    # Best score box
    best_rect = pygame.Rect(sidebar_x, 70, SIDEBAR_WIDTH - TILE_MARGIN * 2, 50)
    draw_rounded_rect(screen, BUTTON_COLOR, best_rect)
    best_label = font_small.render("BEST", True, (230, 220, 210))
    screen.blit(best_label, (best_rect.centerx - best_label.get_width() // 2, 75))
    best_val = font_medium.render(str(max(game.score, game.best_score)), True, WHITE)
    screen.blit(best_val, (best_rect.centerx - best_val.get_width() // 2, 93))

    # New Game button
    btn_rect = pygame.Rect(sidebar_x, 140, SIDEBAR_WIDTH - TILE_MARGIN * 2, 40)
    mouse_pos = pygame.mouse.get_pos()
    btn_color = BUTTON_HOVER if btn_rect.collidepoint(mouse_pos) else BUTTON_COLOR
    draw_rounded_rect(screen, btn_color, btn_rect)
    btn_text = font_small.render("New Game", True, WHITE)
    screen.blit(btn_text, (btn_rect.centerx - btn_text.get_width() // 2, btn_rect.centery - btn_text.get_height() // 2))

    # Instructions
    inst_y = 200
    instructions = [
        "HOW TO PLAY:",
        "",
        "Use arrow keys",
        "to move tiles.",
        "",
        "When two tiles",
        "with the same",
        "number touch,",
        "they merge into",
        "one!",
        "",
        "Goal: Reach 2048!",
    ]
    for i, line in enumerate(instructions):
        color = TEXT_DARK if i == 0 else (140, 130, 120)
        inst_text = font_small.render(line, True, color)
        screen.blit(inst_text, (sidebar_x, inst_y + i * 22))

    # Draw grid
    grid_offset_y = HEADER_HEIGHT
    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            x = TILE_MARGIN + c * (TILE_SIZE + TILE_MARGIN)
            y = grid_offset_y + TILE_MARGIN + r * (TILE_SIZE + TILE_MARGIN)
            value = game.grid[r][c]
            color = get_tile_color(value)
            tile_rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)
            draw_rounded_rect(screen, color, tile_rect)

            if value != 0:
                # Choose font size based on number of digits
                digits = len(str(value))
                if digits <= 3:
                    f = font_large
                elif digits == 4:
                    f = font_medium
                else:
                    f = font_small
                text_color = get_text_color(value)
                text_surf = f.render(str(value), True, text_color)
                text_rect = text_surf.get_rect(center=(x + TILE_SIZE // 2, y + TILE_SIZE // 2))
                screen.blit(text_surf, text_rect)

    # Game over overlay
    if game.game_over:
        overlay = pygame.Surface((grid_area_width, HEIGHT - HEADER_HEIGHT), pygame.SRCALPHA)
        overlay.fill((238, 228, 218, 180))
        screen.blit(overlay, (0, HEADER_HEIGHT))

        go_text = font_large.render("Game Over!", True, TEXT_DARK)
        go_rect = go_text.get_rect(center=(grid_area_width // 2, HEADER_HEIGHT + (HEIGHT - HEADER_HEIGHT) // 2 - 30))
        screen.blit(go_text, go_rect)

        sc_text = font_medium.render(f"Score: {game.score}", True, TEXT_DARK)
        sc_rect = sc_text.get_rect(center=(grid_area_width // 2, HEADER_HEIGHT + (HEIGHT - HEADER_HEIGHT) // 2 + 20))
        screen.blit(sc_text, sc_rect)

    # Win overlay
    if game.won and not game.keep_playing:
        overlay = pygame.Surface((grid_area_width, HEIGHT - HEADER_HEIGHT), pygame.SRCALPHA)
        overlay.fill((237, 194, 46, 160))
        screen.blit(overlay, (0, HEADER_HEIGHT))

        win_text = font_large.render("You Win!", True, WHITE)
        win_rect = win_text.get_rect(center=(grid_area_width // 2, HEADER_HEIGHT + (HEIGHT - HEADER_HEIGHT) // 2 - 30))
        screen.blit(win_text, win_rect)

        cont_text = font_small.render("Press any arrow key to continue", True, WHITE)
        cont_rect = cont_text.get_rect(center=(grid_area_width // 2, HEADER_HEIGHT + (HEIGHT - HEADER_HEIGHT) // 2 + 20))
        screen.blit(cont_text, cont_rect)

    pygame.display.flip()


def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("2048")
    clock = pygame.time.Clock()

    font_large = pygame.font.SysFont(FONT_NAME, 48, bold=True)
    font_medium = pygame.font.SysFont(FONT_NAME, 32, bold=True)
    font_small = pygame.font.SysFont(FONT_NAME, 18, bold=True)

    game = Game2048()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if game.game_over:
                    pass  # ignore moves when game over
                elif game.won and not game.keep_playing:
                    game.keep_playing = True
                else:
                    if event.key == pygame.K_LEFT:
                        game.move_left()
                    elif event.key == pygame.K_RIGHT:
                        game.move_right()
                    elif event.key == pygame.K_UP:
                        game.move_up()
                    elif event.key == pygame.K_DOWN:
                        game.move_down()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # left click
                    grid_area_width = GRID_SIZE * TILE_SIZE + (GRID_SIZE + 1) * TILE_MARGIN
                    sidebar_x = grid_area_width + TILE_MARGIN
                    btn_rect = pygame.Rect(sidebar_x, 140, SIDEBAR_WIDTH - TILE_MARGIN * 2, 40)
                    if btn_rect.collidepoint(event.pos):
                        game.best_score = max(game.score, game.best_score)
                        game.reset()

        render_game(screen, game, font_large, font_medium, font_small)
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
