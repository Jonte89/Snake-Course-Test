import pygame
import random
import sys

# Constants
WIDTH = 1200
HEIGHT = 1000
BLOCK_SIZE = 20
SPEED = 15

# Colors
WHITE = (240, 240, 240)
BLACK = (30, 30, 30)
RED = (255, 69, 58)
GREEN = (50, 215, 75)
DARK_GREEN = (34, 139, 34)
LIME_GREEN = (50, 205, 50)
PYTHON_TAN = (210, 180, 140)
PYTHON_BROWN = (139, 69, 19)
PYTHON_DARK = (50, 30, 20)
BLUE = (10, 132, 255)
BG_COLOR = (28, 28, 30)

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.display = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption('Snake Game')
        self.clock = pygame.time.Clock()
        
        # Load and scale the user's face image
        try:
            # We first try to load it. If it fails, it will jump to except.
            raw_img = pygame.image.load('IMG_7269.jpeg')
            raw_img = raw_img.convert_alpha()
            # Make the head ~1.4x larger than the body
            head_size = int(BLOCK_SIZE * 1.4)
            scaled_img = pygame.transform.scale(raw_img, (head_size, head_size))
            self.head_img = self.get_circular_surface(scaled_img)
        except (pygame.error, FileNotFoundError):
            self.head_img = None
            print("Warning: IMG_7269.jpeg not found, using default head.")
            
        self.reset()

    def get_circular_surface(self, image):
        """Creates a circular mask for the image."""
        size = image.get_size()
        mask = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.ellipse(mask, (255, 255, 255, 255), (0, 0, *size))
        
        result = pygame.Surface(size, pygame.SRCALPHA)
        result.blit(image, (0, 0))
        result.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        return result

    def reset(self):
        self.x = WIDTH / 2
        self.y = HEIGHT / 2
        self.x_change = 0
        self.y_change = 0
        self.snake_list = []
        self.length_of_snake = 1
        
        self.foodx = round(random.randrange(0, WIDTH - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
        self.foody = round(random.randrange(0, HEIGHT - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
        self.score = 0
        self.game_over = False
        self.game_close = False

    def message(self, msg, color, pos):
        font_style = pygame.font.SysFont("bahnschrift", 25)
        mesg = font_style.render(msg, True, color)
        self.display.blit(mesg, pos)

    def draw_snake(self):
        for i, x in enumerate(self.snake_list):
            center_x = int(x[0] + BLOCK_SIZE / 2)
            center_y = int(x[1] + BLOCK_SIZE / 2)
            
            # Head rendering
            if i == len(self.snake_list) - 1:
                if self.head_img:
                    # Determine rotation based on movement direction
                    angle = 0
                    if self.x_change > 0: angle = -90
                    elif self.x_change < 0: angle = 90
                    elif self.y_change > 0: angle = 180
                    elif self.y_change < 0: angle = 0
                    
                    rotated_head = pygame.transform.rotate(self.head_img, angle)
                    rect = rotated_head.get_rect(center=(center_x, center_y))
                    self.display.blit(rotated_head, rect.topleft)
                else:
                    pygame.draw.circle(self.display, PYTHON_TAN, (center_x, center_y), int(BLOCK_SIZE / 1.2))
            
            # Realistic Python Body
            else:
                taper_factor = 0.75 + (0.25 * (i / len(self.snake_list)))
                radius = int((BLOCK_SIZE / 1.6) * taper_factor)
                
                # Base body (Tan)
                pygame.draw.circle(self.display, PYTHON_TAN, (center_x, center_y), radius)
                
                # Python blotches (randomized pattern)
                # We use the segment index as a seed for consistent randomness per segment
                random.seed(i)
                for _ in range(3):
                    blotch_color = random.choice([PYTHON_BROWN, PYTHON_DARK])
                    offset_x = random.randint(-radius//2, radius//2)
                    offset_y = random.randint(-radius//2, radius//2)
                    blotch_radius = random.randint(radius//3, radius//2)
                    pygame.draw.circle(self.display, blotch_color, (center_x + offset_x, center_y + offset_y), blotch_radius)
                
                # Reset seed for other game logic
                random.seed()

    def run(self):
        while not self.game_over:

            while self.game_close:
                self.display.fill(BLACK)
                self.message("Game Over!", RED, [WIDTH / 2.5, HEIGHT / 4])
                self.message("Press C-Play Again or Q-Quit", WHITE, [WIDTH / 6, HEIGHT / 2])
                self.message(f"Your Score: {self.score}", GREEN, [WIDTH / 2.5, HEIGHT / 1.5])
                pygame.display.update()

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_q:
                            self.game_over = True
                            self.game_close = False
                        if event.key == pygame.K_c:
                            self.reset()
                    if event.type == pygame.QUIT:
                        self.game_over = True
                        self.game_close = False

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.game_over = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT and self.x_change == 0:
                        self.x_change = -BLOCK_SIZE
                        self.y_change = 0
                    elif event.key == pygame.K_RIGHT and self.x_change == 0:
                        self.x_change = BLOCK_SIZE
                        self.y_change = 0
                    elif event.key == pygame.K_UP and self.y_change == 0:
                        self.y_change = -BLOCK_SIZE
                        self.x_change = 0
                    elif event.key == pygame.K_DOWN and self.y_change == 0:
                        self.y_change = BLOCK_SIZE
                        self.x_change = 0

            if self.x >= WIDTH or self.x < 0 or self.y >= HEIGHT or self.y < 0:
                self.game_close = True
            
            self.x += self.x_change
            self.y += self.y_change
            self.display.fill(BG_COLOR)
            
            # Draw food as a circle
            pygame.draw.circle(self.display, RED, 
                               (int(self.foodx + BLOCK_SIZE/2), int(self.foody + BLOCK_SIZE/2)), 
                               int(BLOCK_SIZE/2))
            
            snake_head = []
            snake_head.append(self.x)
            snake_head.append(self.y)
            self.snake_list.append(snake_head)
            
            if len(self.snake_list) > self.length_of_snake:
                del self.snake_list[0]

            for x in self.snake_list[:-1]:
                if x == snake_head:
                    self.game_close = True

            self.draw_snake()
            self.message(f"Score: {self.score}", WHITE, [0, 0])
            
            pygame.display.update()

            if self.x == self.foodx and self.y == self.foody:
                self.foodx = round(random.randrange(0, WIDTH - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
                self.foody = round(random.randrange(0, HEIGHT - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
                self.length_of_snake += 1
                self.score += 10

            self.clock.tick(SPEED)

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = SnakeGame()
    game.run()
