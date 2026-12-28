from src.widget import mask_account_cart, get_date


def test_mask_account_cart():
    assert mask_account_cart("Maestro 1596837868705199") == "Maestro 1596 83** **** 5199"

def test_get_date():
    assert get_date("2024-03-11T02:26:18.671407") == "11.03.2024"




