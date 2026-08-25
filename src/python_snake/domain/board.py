import random
from typing import Sequence

from python_snake.domain.food import Food
from python_snake.domain.position import Position
from python_snake.domain.snake import Snake


class Board:
    def __init__(self, width: int, height: int):
        if width <= 0 or height <= 0:
            raise ValueError("Board dimensions must be positive integers.")

        self.width = width
        self.height = height

    def is_within_bounds(self, position: Position) -> bool:
        """Check if a given position is within the board's boundaries."""
        return 0 <= position.x < self.width and 0 <= position.y < self.height

    def generate_food_position(
            self, 
            snakes: Sequence[Snake], 
            existing_food: Sequence[Food]) -> Position:
        """Generate a random position for food 
        that is not occupied by any snake or existing food."""
        occupied_positions = {segment for snake in snakes for segment in snake.body}
        occupied_positions.update(food.position for food in existing_food)

        all_positions = {
            Position(x, y)
            for x in range(self.width)
            for y in range(self.height)
        }

        available_positions = list(all_positions - set(occupied_positions))

        if not available_positions:
            raise ValueError("No available space to generate food.")

        return random.choice(available_positions)