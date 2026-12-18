from operator import itemgetter

class Piece:
    def __init__(self, id, title, composer, duration, orch_id):
        self.id = id
        self.title = title
        self.composer = composer
        self.duration = duration
        self.orch_id = orch_id

    def __repr__(self):
        return '{} by {}, duration: {}'.format(
            self.title,
            self.composer,
            self.duration
        )

class Orchestra:
    def __init__(self, id, conductor, name):
        self.id = id
        self.conductor = conductor
        self.name = name

    def __repr__(self):
        return 'The {} orchestra performs under the direction of conductor {}'.format(
            self.name,
            self.conductor
        )

class Repertoire:
    def __init__(self, orch_id, piece_id):
        self.orch_id = orch_id
        self.piece_id = piece_id


orchestras = [
    Orchestra(1, 'Sokolov', 'Academic Symphony'),
    Orchestra(2, 'Morozov', 'Grand Symphony'),
    Orchestra(3, 'Lebedev', 'Astrakhan Philharmonic'),
    Orchestra(4, 'Volkov', 'Chamber Virtuosi'),
]

pieces = [
    Piece(1, 'Scheherazade', 'Rimsky-Korsakov', 42, 1),
    Piece(2, 'The Nutcracker', 'Tchaikovsky', 90, 2),
    Piece(3, 'Piano Concerto No. 2', 'Rachmaninov', 34, 2),
    Piece(4, 'The Snowstorm', 'Sviridov', 30, 3),
    Piece(5, 'Ruslan and Lyudmila Overture', 'Glinka', 5, 3),
    Piece(6, 'Symphony No. 5', 'Tchaikovsky', 45, 1),
]

repertoires = [
    Repertoire(1, 1),
    Repertoire(1, 6),
    Repertoire(1, 3),
    Repertoire(2, 2),
    Repertoire(2, 3),
    Repertoire(2, 1),
    Repertoire(3, 4),
    Repertoire(3, 5),
    Repertoire(4, 2),
    Repertoire(4, 5),
]

def join_one_to_many(orchestras, pieces):
    return [(piece.title, piece.composer, piece.duration, orch.name)
            for orch in orchestras
            for piece in pieces
            if piece.orch_id == orch.id]


def join_many_to_many(orchestras, pieces, repertoires):
    many_to_many_temp = [(orch.name, rep.piece_id)
                         for orch in orchestras
                         for rep in repertoires
                         if orch.id == rep.orch_id]

    return [(piece.title, piece.composer, piece.duration, orch_name)
            for orch_name, piece_id in many_to_many_temp
            for piece in pieces
            if piece.id == piece_id]


def task1(one_to_many, suffix='ov'):
    """Произведения, у которых фамилия композитора заканчивается на suffix, и их оркестры"""
    return [(title, orch_name)
            for title, composer, _, orch_name in one_to_many
            if composer.endswith(suffix)]


def task2(one_to_many):
    """Оркестры со средней длительностью произведений, отсортированные по ней"""
    durations = {}
    for _, _, duration, orch_name in one_to_many:
        durations.setdefault(orch_name, []).append(duration)

    averages = [(orch_name, sum(values) / len(values))
                for orch_name, values in durations.items()]
    return sorted(averages, key=itemgetter(1))


def task3(orchestras, many_to_many, prefix='A'):
    """Оркестры, название которых начинается с prefix, и списки их произведений"""
    return {orch.name: [title for title, _, _, orch_name in many_to_many
                        if orch_name == orch.name]
            for orch in orchestras
            if orch.name.startswith(prefix)}


def main():
    one_to_many = join_one_to_many(orchestras, pieces)
    many_to_many = join_many_to_many(orchestras, pieces, repertoires)

    print("task 1")
    print(task1(one_to_many))

    print("task 2")
    print(task2(one_to_many))

    print("task 3")
    print(task3(orchestras, many_to_many))


if __name__ == '__main__':
    main()
