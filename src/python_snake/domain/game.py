from python_snake.domain.board import Board
from src.python_snake.domain.direction import Direction


class Game:
    def __init__(self, width: int, height: int):
        self.board = Board(width, height)
        self.snakes = []
        self.food_items = []
        self.score = 0
        self.is_game_over = False

    def change_direction(self, direction: Direction) -> None:
        """Delegates direction changes to the Snake if the game is active."""
        if not self.is_game_over:
            self.snake.change_direction(direction)

    def tick(self) -> None:
        """Advance the game state by one tick.

        This method moves the snake, checks for collisions,
        and handles food consumption.
        """
        if self.is_game_over:
            return

        self.snake.move()

        # Check for collisions with walls or self
        if (
            not self.board.is_within_bounds(self.snake.head)
            or self.snake.has_collided()
        ):
            self.is_game_over = True
            return

        # Check for food consumption
        for food in self.food_items:
            if self.snake.head == food.position:
                self.snake.grow(food.grow_factor)
                self.score += 1
                self.food_items.remove(food)
                break  # Only one food can be consumed per tick

    def add_snake(self, snake):
        self.snakes.append(snake)

    def add_food(self, food):
        self.food_items.append(food)
