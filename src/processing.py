def filter_by_state(my_list_dict: list, state='EXECUTED') -> list:
    """Функция filter_by_state, которая принимает список словарей и опционально значение для ключа state (по умолчанию
    'EXECUTED'). Функция возвращает новый список словарей, содержащий только те словари, у которых ключ state
    соответствует указанному значению."""

    return [dict for dict in my_list_dict if dict.get('state') == state]


my_list = [
    {'id': 41428829, 'state': 'EXECUTED', 'date': '2019-07-03T18:35:29.512364'},
    {'id': 939719570, 'state': 'EXECUTED', 'date': '2018-06-30T02:08:58.425572'},
    {'id': 594226727, 'state': 'CANCELED', 'date': '2018-09-12T21:27:25.241689'},
    {'id': 615064591, 'state': 'CANCELED', 'date': '2018-10-14T08:21:33.419441'}
]


def sort_by_date(my_list, descending=True):
    """ Функция возвращает новый список,
    отсортированный по дате (date) на убывание """
    if descending:
        return sorted(my_list, key=lambda x: x.get('date'), reverse=True)
    else:
        return sorted(my_list, key=lambda x: x.get('date'))


sorted_by_date = sort_by_date(my_list)
print(sorted_by_date)
