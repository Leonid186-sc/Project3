from src.generators import filter_by_currency, transactions, transaction_descriptions, card_number_generator

usd_transactions = filter_by_currency(transactions, 'USD')
assert all(transaction['operationAmount']['currency']['code'] == 'USD' for transaction in usd_transactions)


def test_transaction_descriptions():
    assert all(
        description in ["Перевод организации", "Перевод со счета на счет", "Перевод с карты на карту"] for description
        in transaction_descriptions(transactions))
