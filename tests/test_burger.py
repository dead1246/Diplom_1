from unittest.mock import Mock

import pytest

from praktikum.burger import Burger


@pytest.fixture
def burger():
    return Burger()


def make_bun(name="black bun", price=100):
    bun = Mock()
    bun.get_name.return_value = name
    bun.get_price.return_value = price
    return bun


def make_ingredient(ingredient_type="SAUCE", name="hot sauce", price=50):
    ingredient = Mock()
    ingredient.get_type.return_value = ingredient_type
    ingredient.get_name.return_value = name
    ingredient.get_price.return_value = price
    return ingredient


def test_set_buns_sets_bun(burger):
    bun = make_bun()

    burger.set_buns(bun)

    assert burger.bun == bun


def test_add_ingredient_adds_ingredient_to_list(burger):
    ingredient = make_ingredient()

    burger.add_ingredient(ingredient)

    assert burger.ingredients == [ingredient]


def test_remove_ingredient_removes_ingredient_by_index(burger):
    first_ingredient = make_ingredient(name="hot sauce")
    second_ingredient = make_ingredient(name="cutlet")
    burger.ingredients = [first_ingredient, second_ingredient]

    burger.remove_ingredient(0)

    assert burger.ingredients == [second_ingredient]


@pytest.mark.parametrize(
    "index,new_index,expected_names",
    [
        (0, 2, ["sour cream", "cutlet", "hot sauce"]),
        (2, 0, ["cutlet", "hot sauce", "sour cream"]),
    ],
)
def test_move_ingredient_moves_ingredient_to_new_index(
    burger, index, new_index, expected_names
):
    burger.ingredients = [
        make_ingredient(name="hot sauce"),
        make_ingredient(name="sour cream"),
        make_ingredient(name="cutlet"),
    ]

    burger.move_ingredient(index, new_index)

    assert [ingredient.get_name() for ingredient in burger.ingredients] == expected_names


@pytest.mark.parametrize(
    "bun_price,ingredient_prices,expected_price",
    [
        (100, [], 200),
        (125, [50], 300),
        (200, [25, 75, 100], 600),
    ],
)
def test_get_price_returns_bun_price_twice_plus_ingredients(
    burger, bun_price, ingredient_prices, expected_price
):
    burger.set_buns(make_bun(price=bun_price))
    for price in ingredient_prices:
        burger.add_ingredient(make_ingredient(price=price))

    assert burger.get_price() == expected_price


def test_get_receipt_returns_formatted_receipt(burger):
    burger.set_buns(make_bun(name="black bun", price=100))
    burger.add_ingredient(make_ingredient("SAUCE", "hot sauce", 50))
    burger.add_ingredient(make_ingredient("FILLING", "cutlet", 150))

    receipt = burger.get_receipt()

    assert receipt == (
        "(==== black bun ====)\n"
        "= sauce hot sauce =\n"
        "= filling cutlet =\n"
        "(==== black bun ====)\n"
        "\n"
        "Price: 400"
    )
