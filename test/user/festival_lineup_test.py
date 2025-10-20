import pytest
from src import festival_lineup


def test_example_1():
    pairs = [
        ["charisma", "zeal"],
        ["fusion", "charisma"],
        ["starter", "beats"],
        ["beats", "fusion"],
        ["zeal", "vibez"],
    ]
    expected = ["starter", "beats", "fusion", "charisma", "zeal", "vibez"]
    assert festival_lineup(pairs) == expected


def test_example_2():
    pairs = [
        ["starter", "zeal"],
        ["zeal", "starter"],
        ["starter", "beats"],
        ["beats", "starter"],
    ]
    expected = ["starter", "beats", "starter", "zeal", "starter"]
    assert festival_lineup(pairs) == expected
