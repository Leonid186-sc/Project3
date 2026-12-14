from src.masks import get_mask_card_number, get_mask_account

# Тестируем get_mask_card_number
print(get_mask_card_number("7000792289606361"))  # Должно вывести: 7000 79** **** 6361

# Тестируем get_mask_account
print(get_mask_account("73654108430135874305"))  # Должно вывести: **4305
