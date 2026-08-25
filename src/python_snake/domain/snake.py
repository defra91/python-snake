from collections import deque
from typing import Sequence

from python_snake.domain.direction import Direction
from python_snake.domain.position import Position


class Snake:
    def __init__(
            self, 
            name: str,
            color: str,
            initial_body: Sequence[Position], 
            initial_direction: Direction):
        if not initial_body:
            raise ValueError("Snake must have at least one segment in its body.")

        normalized_name = name.strip()
        if not normalized_name:
            normalized_name = "snake"

        self.name = normalized_name
        self.color = color
        
        self._body: deque[Position] = deque(initial_body)
        self.direction: Direction = initial_direction

    @property
    def head(self) -> Position:
        """Returns the current position of the snake's head."""
        return self._body[0]
    
    @property
    def body(self) -> tuple[Position, ...]:
        """Returns a tuple representing 
        the current positions of the snake's body segments.
        """
        return tuple(self._body)

    def change_direction(self, new_direction: Direction) -> None:
        """Change the snake's direction if the new direction is not opposite."""
        if new_direction != self.direction.opposite:
            self.direction = new_direction

    def move(self) -> None:
        """Move the snake in the current direction.

        The snake's head moves to a new position based on its current direction,
        and the tail segment is removed to simulate movement.
        """
        new_head = self.head.move(self.direction)
        self._body.appendleft(new_head)
        self._body.pop()

    def grow(self) -> None:
        """Moves the snake forward and grows it by retaining the tail."""
        new_head = self.head.move(self.direction)
        self._body.appendleft(new_head)

    def has_collision_with_self(self) -> bool:
        """Check if the snake's head collides with its body."""
        return self.head in tuple(self._body)[1:]