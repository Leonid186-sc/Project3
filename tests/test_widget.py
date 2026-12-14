import unittest
from src.widget import mask_account_cart, get_date

class TestWidgetFunctions(unittest.TestCase):
    def test_mask_account_cart(self):
        # Пример проверки функции mask_account_cart
        self.assertEqual(mask_account_cart("Visa Platinum 7000792289606361"), "Visa Platinum 7000 79** **** 6361")
        self.assertEqual(mask_account_cart("Счет 73654108430135874305"), "Счет **4305")

    def test_get_date(self):
        # Пример проверки функции get_date
        self.assertEqual(get_date("2024-03-11T02:26:18.671407"), "11.03.2024")

if __name__ == '__main__':
    unittest.main()



