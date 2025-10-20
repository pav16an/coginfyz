import pytest
from src import festival_lineup


def test_example_1():
    performances = [
        ["charisma", "zeal"],
        ["fusion", "charisma"],
        ["starter", "beats"],
        ["beats", "fusion"],
        ["zeal", "vibez"],
    ]
    assert festival_lineup(performances) == [
        "starter",
        "beats",
        "fusion",
        "charisma",
        "zeal",
        "vibez",
    ]


def test_example_2():
    performances = [
        ["starter", "zeal"],
        ["zeal", "starter"],
        ["starter", "beats"],
        ["beats", "starter"],
    ]
    assert festival_lineup(performances) == [
        "starter",
        "beats",
        "starter",
        "zeal",
        "starter",
    ]
