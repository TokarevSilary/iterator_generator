class FlatIterator:

    def __init__(self, list_of_list):
        self.list = list_of_list
        self.item = []
        self.status = True
    def string_item(self, list_item):
        if self.item :
            self.item_word = self.item.pop()
            if isinstance(self.item_word, list):
                self.item.extend(reversed(self.item_word))
                return self.__next__()
            else:
                return self.item_word
        else:
            self.status = True
            self.cursor += 1
            return  self.__next__()

    def __iter__(self):
        self.cursor = 0
        self.item_num = -1
        return self

    def __next__(self):
        if self.status:
            if self.cursor >= len(self.list) and not self.item:
                raise StopIteration
            if isinstance(self.list[self.cursor], list):
                self.status = False
                self.item.extend(reversed(self.list[self.cursor]))
                return self.__next__()
            else:
                self.cursor += 1
                return self.list[self.cursor][self.item_num]
        return self.string_item(self)



def test_3():
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']


if __name__ == '__main__':
    test_3()