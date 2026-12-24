import pytest


@pytest.fixture
def mask():
    return "7000 79** **** 6361"

@pytest.mark.parametrize('card_number, expected', [(7000792289606361, "7000 79** **** 6361")])

def test_get_mask_card_number(card_number, expected):
    assert get_mask_card_number(card_number) == expected

@pytest.fixture
def mask_kart():
    return "Maestro 1596 83** **** 5199"

def date():
    return "11.03.2024"


@pytest.fixture
def sort_my_list():
    return sorted(my_list, key=lambda x: x['date'], reverse=True)




