from python_snake.domain.food import Food
from python_snake.domain.position import Position


def test_food_initialization():
    position = Position(3, 4)
    food = Food(position, name="Apple", color="Red", grow_factor=2)

    assert food.position == position
    assert food.name == "Apple"
    assert food.color == "Red"
    assert food.grow_factor == 2


def test_food_initialization_with_invalid_grow_factor():
    position = Position(3, 4)

    try:
        Food(position, name="Banana", color="Yellow", grow_factor=0)
    except ValueError as e:
        assert str(e) == "Grow factor must be a positive integer."
    else:
        assert False, "Expected ValueError for non-positive grow factor"
