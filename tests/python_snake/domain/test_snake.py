from python_snake.domain.direction import Direction
from python_snake.domain.position import Position
from python_snake.domain.snake import Snake


def test_snake_initialization():
    initial_body = [Position(5, 5), Position(5, 6), Position(5, 7)]
    snake = Snake("TestSnake", "green", initial_body, Direction.UP)

    assert snake.name == "TestSnake"
    assert snake.color == "green"
    assert snake.body == tuple(initial_body)
    assert snake.direction == Direction.UP


def test_snake_initialization_with_empty_name():
    initial_body = [Position(5, 5)]
    snake = Snake("   ", "blue", initial_body, Direction.LEFT)

    assert snake.name == "snake"  # Default name when input is empty or whitespace
    assert snake.color == "blue"
    assert snake.body == tuple(initial_body)
    assert snake.direction == Direction.LEFT


def test_snake_initialization_with_empty_body():
    try:
        Snake("TestSnake", "red", [], Direction.RIGHT)
    except ValueError as e:
        assert str(e) == "Snake must have at least one segment in its body."
    else:
        assert False, "Expected ValueError for empty body"


def test_snake_head():
    initial_body = [Position(5, 5), Position(5, 6), Position(5, 7)]
    snake = Snake("TestSnake", "green", initial_body, Direction.UP)

    assert snake.head == Position(5, 5)


def test_snake_body():
    initial_body = [Position(5, 5), Position(5, 6), Position(5, 7)]
    snake = Snake("TestSnake", "green", initial_body, Direction.UP)

    assert snake.body == tuple(initial_body)


def test_snake_change_direction():
    initial_body = [Position(5, 5), Position(5, 6), Position(5, 7)]
    snake = Snake("TestSnake", "green", initial_body, Direction.UP)

    # Change to a valid direction
    snake.change_direction(Direction.LEFT)
    assert snake.direction == Direction.LEFT

    # Attempt to change to the opposite direction (should not change)
    snake.change_direction(Direction.RIGHT)
    assert snake.direction == Direction.LEFT  # Should remain LEFT


def test_snake_move():
    initial_body = [Position(5, 5), Position(5, 6), Position(5, 7)]
    snake = Snake("TestSnake", "green", initial_body, Direction.UP)

    snake.move()
    expected_body_after_move = [Position(5, 4), Position(5, 5), Position(5, 6)]
    assert snake.body == tuple(expected_body_after_move)


def test_snake_grow():
    initial_body = [Position(5, 5), Position(5, 6), Position(5, 7)]
    snake = Snake("TestSnake", "green", initial_body, Direction.UP)

    snake.grow()
    expected_body_after_grow = [
        Position(5, 4),
        Position(5, 5),
        Position(5, 6),
        Position(5, 7),
    ]
    assert snake.body == tuple(expected_body_after_grow)


def test_snake_collision_with_self():
    initial_body = [
        Position(5, 5),
        Position(5, 6),
        Position(5, 7),
        Position(5, 8),
        Position(5, 9),
    ]
    snake = Snake("TestSnake", "green", initial_body, Direction.UP)

    assert snake.has_collision_with_self() is False

    # Move the snake to a position where it collides with itself
    snake.change_direction(Direction.LEFT)
    snake.move()
    snake.change_direction(Direction.DOWN)
    snake.move()
    snake.change_direction(Direction.RIGHT)
    snake.move()

    assert snake.has_collision_with_self() is True
