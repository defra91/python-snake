from python_snake.domain.position import Position


class Food:
    def __init__(self, position: Position, name: str, color: str, grow_factor: int):
        if grow_factor <= 0:
            raise ValueError("Grow factor must be a positive integer.")

        self.name = name
        self.color = color
        self.grow_factor = grow_factor

        self.position = position
