import pytest

from python_snake.domain.board import Board
from python_snake.domain.direction import Direction
from python_snake.domain.food import Food
from python_snake.domain.position import Position
from python_snake.domain.snake import Snake


def test_board_initialization():
    width = 20
    height = 15
    board = Board(width, height)

    assert board.width == width
    assert board.height == height


@pytest.mark.parametrize(
    ("width", "height"),
    [
        (-5, 10),
        (10, -5),
        (0, 10),
        (10, 0),
    ],
)
def test_board_initialization_invalid_dimensions(width, height):
    with pytest.raises(ValueError):
        Board(width, height)


def test_is_within_bounds():
    board = Board(10, 10)

    assert board.is_within_bounds(Position(5, 5)) is True
    assert board.is_within_bounds(Position(0, 0)) is True
    assert board.is_within_bounds(Position(9, 9)) is True
    assert board.is_within_bounds(Position(-1, 5)) is False
    assert board.is_within_bounds(Position(5, -1)) is False
    assert board.is_within_bounds(Position(10, 5)) is False
    assert board.is_within_bounds(Position(5, 10)) is False


def test_generate_food_position_no_available_space():
    board = Board(2, 2)
    snake = Snake(
        "Snake", 
        "red", 
        [Position(0, 0), Position(0, 1), Position(1, 0), Position(1, 1)],
        Direction.UP)
    existing_food = []

    with pytest.raises(ValueError):
        board.generate_food_position([snake], existing_food)


def test_generate_food_position_with_available_space():
    board = Board(3, 3)
    snake = Snake(
        "Snake", 
        "red", 
        [Position(0, 0), Position(0, 1)],
        Direction.UP)
    existing_food = [Food(Position(1, 1), name="Apple", color="Red", grow_factor=1)]

    food_position = board.generate_food_position([snake], existing_food)

    assert food_position not in snake.body
    assert food_position not in existing_food
    assert board.is_within_bounds(food_position)