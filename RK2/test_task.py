import unittest

from task import (Orchestra, Piece, Repertoire, join_many_to_many,
                  join_one_to_many, task1, task2, task3)


class TestRK1(unittest.TestCase):
    def setUp(self):
        self.orchestras = [
            Orchestra(1, 'Ivanov', 'Youth Orchestra'),
            Orchestra(2, 'Petrov', 'Aurora'),
            Orchestra(3, 'Sidorov', 'Empty Hall'),
        ]
        self.pieces = [
            Piece(1, 'Prince Igor', 'Borodin', 50, 1),
            Piece(2, 'The Bells', 'Rachmaninov', 35, 1),
            Piece(3, 'Time, Forward!', 'Sviridov', 4, 2),
            Piece(4, 'Kamarinskaya', 'Glinka', 7, 2),
        ]
        self.repertoires = [
            Repertoire(1, 1),
            Repertoire(2, 1),
            Repertoire(2, 3),
            Repertoire(3, 4),
        ]
        self.one_to_many = join_one_to_many(self.orchestras, self.pieces)
        self.many_to_many = join_many_to_many(
            self.orchestras, self.pieces, self.repertoires)

    def test_task1_composers_ending_with_ov(self):
        self.assertEqual(task1(self.one_to_many), [
            ('The Bells', 'Youth Orchestra'),
            ('Time, Forward!', 'Aurora'),
        ])

    def test_task2_average_duration_sorted(self):
        # 'Empty Hall' без произведений не должен попасть в результат
        self.assertEqual(task2(self.one_to_many), [
            ('Aurora', 5.5),
            ('Youth Orchestra', 42.5),
        ])

    def test_task3_orchestras_starting_with_a(self):
        # 'Prince Igor' связан с 'Aurora' только через репертуар
        self.assertEqual(task3(self.orchestras, self.many_to_many), {
            'Aurora': ['Prince Igor', 'Time, Forward!'],
        })


if __name__ == '__main__':
    unittest.main()
