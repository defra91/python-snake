from python_snake.domain.direction import Direction
from python_snake.domain.position import Position


def test_move():
    position = Position(5, 5)

    new_position_up = position.move(Direction.UP)
    assert new_position_up == Position(5, 4)

    new_position_down = position.move(Direction.DOWN)
    assert new_position_down == Position(5, 6)

    new_position_left = position.move(Direction.LEFT)
    assert new_position_left == Position(4, 5)

    new_position_right = position.move(Direction.RIGHT)
    assert new_position_right == Position(6, 5)
