def get_mask_card_number(card_number: str) -> str:
    """Маскирует номер карты в формате ХХХХ ХХ** **** ХХХХ"""
    if len(card_number) == 16:
        return f"{card_number[:4]} {card_number[4:6]}** **** {card_number[-4:]}"
print(get_mask_card_number("7000792289606361"))


def get_mask_account(mask_account: str) -> str:
    """маскирует номер счёта в формате **ХХХХ"""
    if len(mask_account) >= 4:
        return f"**{mask_account[-4:]}"
print(get_mask_account("73654108430135874305"))

