class FlatIterator:
    def __init__(self, list_of_lists_1):
        self.list = list_of_lists_1

    def __iter__(self):
        self.cursor = 0
        self.item_num = -1
        return self

    def __next__(self):
        if self.cursor == len(self.list) - 1 and self.item_num == len(self.list[self.cursor]) - 1  :
            raise StopIteration
        self.item_num += 1
        if len(self.list[self.cursor]) == self.item_num:
            self.cursor += 1
            self.item_num = 0
        return self.list[self.cursor][self.item_num]


def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':

    test_1()
