from src.generators import filter_by_currency, transactions, transaction_descriptions, card_number_generator

usd_transactions = filter_by_currency(transactions, 'USD')
assert all(transaction['operationAmount']['currency']['code'] == 'USD' for transaction in usd_transactions)


def test_transaction_descriptions():
    assert all(
        description in ["Перевод организации", "Перевод со счета на счет", "Перевод с карты на карту"] for description
        in transaction_descriptions(transactions))


def test_card_number_generator():
    card_number = card_number_generator(1, 5)
    assert next(card_number) == "0000 0000 0000 0001"
    assert next(card_number) == "0000 0000 0000 0002"
    assert next(card_number) == "0000 0000 0000 0003"
    assert next(card_number) == "0000 0000 0000 0004"
