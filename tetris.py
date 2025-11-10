import pygame
import random

# Initialize Pygame
pygame.init()

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
COLORS = [
    (0, 255, 255),  # Cyan
    (0, 0, 255),    # Blue
    (255, 165, 0),  # Orange
    (255, 255, 0),  # Yellow
    (0, 255, 0),    # Green
    (128, 0, 128),  # Purple
    (255, 0, 0)     # Red
]

AMINO_ACIDS = [
    'Ala', 'Arg', 'Asn', 'Asp', 'Cys',
    'Gln', 'Glu', 'Gly', 'His', 'Ile',
    'Leu', 'Lys', 'Met', 'Phe', 'Pro',
    'Ser', 'Thr', 'Trp', 'Tyr', 'Val'
]

# Game dimensions
BLOCK_SIZE = 30
GRID_WIDTH = 10
GRID_HEIGHT = 20
SCREEN_WIDTH = BLOCK_SIZE * (GRID_WIDTH + 8)  # Extra space for next piece
SCREEN_HEIGHT = BLOCK_SIZE * GRID_HEIGHT

# Tetromino shapes
SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1], [1, 1]],  # O
    [[1, 1, 1], [0, 1, 0]],  # T
    [[1, 1, 1], [1, 0, 0]],  # L
    [[1, 1, 1], [0, 0, 1]],  # J
    [[1, 1, 0], [0, 1, 1]],  # S
    [[0, 1, 1], [1, 1, 0]]   # Z
]

class Tetris:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption('Tetris')
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 18)
        self.reset_game()

    def reset_game(self):
        self.grid = [[None for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = self.new_piece()
        self.game_over = False
        self.score = 0
        self.level = 1
        self.lines_cleared = 0

    def new_piece(self):
        # Choose a random shape and color
        shape = [list(row) for row in random.choice(SHAPES)]
        color = random.choice(COLORS)
        label = random.choice(AMINO_ACIDS)
        label_chars = list(label.upper())
        letters_grid = []
        letters_assigned = 0
        for row in shape:
            letter_row = []
            for cell in row:
                if cell and letters_assigned < len(label_chars):
                    letter_row.append(label_chars[letters_assigned])
                    letters_assigned += 1
                else:
                    letter_row.append(None)
            letters_grid.append(letter_row)
        # Start piece at the top middle
        x = GRID_WIDTH // 2 - len(shape[0]) // 2
        y = 0
        return {'shape': shape, 'color': color, 'letters': letters_grid, 'x': x, 'y': y}

    def valid_move(self, piece, x, y):
        for i, row in enumerate(piece['shape']):
            for j, cell in enumerate(row):
                if cell:
                    if (x + j < 0 or x + j >= GRID_WIDTH or
                        y + i >= GRID_HEIGHT or
                        (y + i >= 0 and self.grid[y + i][x + j])):
                        return False
        return True

    @staticmethod
    def rotate_matrix(matrix):
        return [list(row) for row in zip(*matrix[::-1])]

    def rotate_piece(self):
        # Transpose and reverse rows to rotate 90 degrees clockwise
        rotated_shape = self.rotate_matrix(self.current_piece['shape'])
        rotated_letters = self.rotate_matrix(self.current_piece['letters'])
        if self.valid_move({'shape': rotated_shape, 'x': self.current_piece['x'], 'y': self.current_piece['y']}, 
                          self.current_piece['x'], self.current_piece['y']):
            self.current_piece['shape'] = rotated_shape
            self.current_piece['letters'] = rotated_letters

    def move_piece(self, dx, dy):
        if self.valid_move(self.current_piece, 
                          self.current_piece['x'] + dx, 
                          self.current_piece['y'] + dy):
            self.current_piece['x'] += dx
            self.current_piece['y'] += dy
            return True
        return False

    def lock_piece(self):
        for i, row in enumerate(self.current_piece['shape']):
            for j, cell in enumerate(row):
                if cell:
                    self.grid[self.current_piece['y'] + i][self.current_piece['x'] + j] = {
                        'color': self.current_piece['color'],
                        'letter': self.current_piece['letters'][i][j]
                    }
        self.clear_lines()
        self.current_piece = self.new_piece()
        if not self.valid_move(self.current_piece, self.current_piece['x'], self.current_piece['y']):
            self.game_over = True

    def clear_lines(self):
        lines_to_clear = []
        for i, row in enumerate(self.grid):
            if all(cell is not None for cell in row):
                lines_to_clear.append(i)
        
        for line in lines_to_clear:
            del self.grid[line]
            self.grid.insert(0, [None for _ in range(GRID_WIDTH)])
        
        # Update score
        cleared = len(lines_to_clear)
        if cleared > 0:
            self.lines_cleared += cleared
            self.score += cleared * 100 * self.level
            self.level = self.lines_cleared // 10 + 1

    def draw(self):
        self.screen.fill(BLACK)
        
        # Draw grid
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                if cell:
                    rect = (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE - 1, BLOCK_SIZE - 1)
                    pygame.draw.rect(self.screen, cell['color'], rect)
                    label_surface = self.font_small.render(cell['letter'], True, WHITE)
                    label_rect = label_surface.get_rect(center=(rect[0] + BLOCK_SIZE / 2, rect[1] + BLOCK_SIZE / 2))
                    self.screen.blit(label_surface, label_rect)

        # Draw current piece
        if self.current_piece:
            for i, row in enumerate(self.current_piece['shape']):
                for j, cell in enumerate(row):
                    if cell:
                        rect = ((self.current_piece['x'] + j) * BLOCK_SIZE,
                                (self.current_piece['y'] + i) * BLOCK_SIZE,
                                BLOCK_SIZE - 1, BLOCK_SIZE - 1)
                        pygame.draw.rect(self.screen, self.current_piece['color'], rect)
                        letter = self.current_piece['letters'][i][j]
                        label_surface = self.font_small.render(letter, True, WHITE)
                        label_rect = label_surface.get_rect(
                            center=(rect[0] + BLOCK_SIZE / 2, rect[1] + BLOCK_SIZE / 2))
                        self.screen.blit(label_surface, label_rect)

        # Draw grid lines
        for x in range(GRID_WIDTH + 1):
            pygame.draw.line(self.screen, GRAY,
                           (x * BLOCK_SIZE, 0),
                           (x * BLOCK_SIZE, GRID_HEIGHT * BLOCK_SIZE))
        for y in range(GRID_HEIGHT + 1):
            pygame.draw.line(self.screen, GRAY,
                           (0, y * BLOCK_SIZE),
                           (GRID_WIDTH * BLOCK_SIZE, y * BLOCK_SIZE))

        # Draw score and level
        score_text = self.font_large.render(f'Score: {self.score}', True, WHITE)
        level_text = self.font_large.render(f'Level: {self.level}', True, WHITE)
        self.screen.blit(score_text, (GRID_WIDTH * BLOCK_SIZE + 10, 10))
        self.screen.blit(level_text, (GRID_WIDTH * BLOCK_SIZE + 10, 50))

        if self.game_over:
            game_over_text = self.font_large.render('GAME OVER', True, WHITE)
            self.screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2))

        pygame.display.flip()

    def run(self):
        fall_time = 0
        fall_speed = 0.5  # seconds
        last_time = pygame.time.get_ticks()

        while True:
            current_time = pygame.time.get_ticks()
            delta_time = (current_time - last_time) / 1000.0
            last_time = current_time

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN and not self.game_over:
                    if event.key == pygame.K_LEFT:
                        self.move_piece(-1, 0)
                    elif event.key == pygame.K_RIGHT:
                        self.move_piece(1, 0)
                    elif event.key == pygame.K_DOWN:
                        self.move_piece(0, 1)
                    elif event.key == pygame.K_UP:
                        self.rotate_piece()
                    elif event.key == pygame.K_SPACE:
                        while self.move_piece(0, 1):
                            pass
                        self.lock_piece()
                    elif event.key == pygame.K_r:
                        self.reset_game()

            if not self.game_over:
                fall_time += delta_time
                if fall_time >= fall_speed / self.level:
                    fall_time = 0
                    if not self.move_piece(0, 1):
                        self.lock_piece()

            self.draw()
            self.clock.tick(60)

if __name__ == '__main__':
    game = Tetris()
    game.run() 