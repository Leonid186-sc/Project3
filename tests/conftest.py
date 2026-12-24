import pytest


@pytest.fixture
def mask():
    return "7000 79** **** 6361"


@pytest.fixture
def mask_kart():
    return "Maestro 1596 83** **** 5199"

def date():
    return "11.03.2024"


@pytest.fixture
def sort_my_list():
    return sorted(my_list, key=lambda x: x['date'], reverse=True)




