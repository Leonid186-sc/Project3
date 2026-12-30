from src.widget import mask_account_cart, get_date


def test_mask_account_cart():
    assert mask_account_cart("Maestro 1596837868705199") == "Maestro 1596 83** **** 5199"



