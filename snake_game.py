# snake_game.py - COMPLETE FIX
import pygame
import random
import numpy as np
from enum import Enum
from collections import namedtuple

# Initialize Pygame
pygame.init()
font = pygame.font.Font(None, 36)

class Direction(Enum):
    RIGHT = 1
    LEFT = 2
    UP = 3
    DOWN = 4

Point = namedtuple('Point', 'x, y')

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
GREEN1 = (0, 150, 0)
GREEN2 = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

class SnakeGame:
    def __init__(self, width=640, height=480, block_size=20):
        self.width = width
        self.height = height
        self.block_size = block_size
        
        # Display - ADDED FLAGS TO PREVENT FREEZING
        pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption('Snake Game - RL')
        self.display = pygame.display.get_surface()
        self.clock = pygame.time.Clock()
        
        # Initialize game
        self.reset()
    
    def reset(self):
        """Reset the game state"""
        # Snake starting position (center)
        self.direction = Direction.RIGHT
        head = Point(self.width//2, self.height//2)
        self.snake = [head,
                      Point(head.x - self.block_size, head.y),
                      Point(head.x - (2 * self.block_size), head.y)]
        self.score = 0
        self.food = None
        self._place_food()
        self.frame_iteration = 0
        return self._get_state()
    
    def _place_food(self):
        """Place food in random position not occupied by snake"""
        max_x = (self.width - self.block_size) // self.block_size
        max_y = (self.height - self.block_size) // self.block_size
        x = random.randint(0, max_x) * self.block_size
        y = random.randint(0, max_y) * self.block_size
        self.food = Point(x, y)
        if self.food in self.snake:
            self._place_food()
    
    def play_step(self, action):
        """
        Take a step in the game
        action: [straight, right, left]
        returns: reward, game_over, score
        """
        self.frame_iteration += 1
        
        # 1. Handle pygame events to prevent freezing
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
        
        # 2. Move snake
        self._move(action)
        head = self.snake[0]
        dx, dy = self._get_direction_vector()
        new_head = Point(head.x + dx, head.y + dy)
        self.snake.insert(0, new_head)
        
        # 3. Check collision with food
        reward = 0
        game_over = False
        
        if self.snake[0] == self.food:
            self.score += 1
            reward = 10
            self._place_food()
        else:
            self.snake.pop()
        
        # 4. Check collisions
        if self._is_collision():
            game_over = True
            reward = -10
            
        # 5. Check if game is taking too long
        if not game_over and self.frame_iteration > 100 * len(self.snake):
            game_over = True
            reward = -10
        
        # 6. Update UI
        self._update_ui()
        self.clock.tick(20)  # Increased speed for training
        
        # 7. Return results
        return self._get_state(), reward, game_over, self.score
    
    def _get_direction_vector(self):
        """Get movement vector for current direction"""
        if self.direction == Direction.RIGHT:
            return self.block_size, 0
        elif self.direction == Direction.LEFT:
            return -self.block_size, 0
        elif self.direction == Direction.UP:
            return 0, -self.block_size
        elif self.direction == Direction.DOWN:
            return 0, self.block_size
    
    def _move(self, action):
        """Update direction based on action"""
        clockwise = [Direction.RIGHT, Direction.DOWN, Direction.LEFT, Direction.UP]
        idx = clockwise.index(self.direction)
        
        if np.array_equal(action, [1, 0, 0]):
            new_dir = clockwise[idx]
        elif np.array_equal(action, [0, 1, 0]):
            new_dir = clockwise[(idx + 1) % 4]
        else:
            new_dir = clockwise[(idx - 1) % 4]
        
        self.direction = new_dir
    
    def _is_collision(self, pt=None):
        """Check if point collides with walls or itself"""
        if pt is None:
            pt = self.snake[0]
        
        # Hit wall
        if (pt.x > self.width - self.block_size or 
            pt.x < 0 or
            pt.y > self.height - self.block_size or 
            pt.y < 0):
            return True
        
        # Hit itself
        if pt in self.snake[1:]:
            return True
        
        return False
    
    def _get_state(self):
        """Get state representation for RL agent"""
        head = self.snake[0]
        point_left = Point(head.x - self.block_size, head.y)
        point_right = Point(head.x + self.block_size, head.y)
        point_up = Point(head.x, head.y - self.block_size)
        point_down = Point(head.x, head.y + self.block_size)
        
        dir_left = self.direction == Direction.LEFT
        dir_right = self.direction == Direction.RIGHT
        dir_up = self.direction == Direction.UP
        dir_down = self.direction == Direction.DOWN
        
        state = [
            # Danger straight
            (dir_right and self._is_collision(point_right)) or
            (dir_left and self._is_collision(point_left)) or
            (dir_up and self._is_collision(point_up)) or
            (dir_down and self._is_collision(point_down)),
            
            # Danger right
            (dir_up and self._is_collision(point_right)) or
            (dir_down and self._is_collision(point_left)) or
            (dir_left and self._is_collision(point_up)) or
            (dir_right and self._is_collision(point_down)),
            
            # Danger left
            (dir_down and self._is_collision(point_right)) or
            (dir_up and self._is_collision(point_left)) or
            (dir_right and self._is_collision(point_up)) or
            (dir_left and self._is_collision(point_down)),
            
            # Direction
            dir_left,
            dir_right,
            dir_up,
            dir_down,
            
            # Food location
            self.food.x < head.x,
            self.food.x > head.x,
            self.food.y < head.y,
            self.food.y > head.y
        ]
        
        return np.array(state, dtype=int)
    
    def _update_ui(self):
        """Update the game display"""
        self.display.fill(BLACK)
        
        # Draw snake
        for idx, point in enumerate(self.snake):
            color = GREEN1 if idx == 0 else GREEN2
            rect = pygame.Rect(point.x, point.y, self.block_size, self.block_size)
            pygame.draw.rect(self.display, color, rect)
            pygame.draw.rect(self.display, WHITE, rect, 2)
        
        # Draw food
        if self.food:
            pygame.draw.rect(self.display, RED, 
                           pygame.Rect(self.food.x, self.food.y, self.block_size, self.block_size))
        
        # Draw score
        score_text = font.render(f'Score: {self.score}', True, WHITE)
        self.display.blit(score_text, (10, 10))
        
        pygame.display.flip()