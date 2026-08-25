from dataclasses import dataclass

from python_snake.domain.direction import Direction


@dataclass(frozen=True)
class Position:
    x: int
    y: int

    def move(self, direction: Direction, factor: int = 1) -> "Position":
        """Calculate and return a new Position shifted by one unit.

        The new position is offset by one unit in the given direction.
        """
        dx, dy = direction.value
        return Position(self.x + dx * factor, self.y + dy * factor)
