from search import binary_search


def test_normal_search():
    assert binary_search([1, 2, 3, 4], 3) == 2


def test_duplicates():
    assert binary_search([1, 2, 2, 2, 3], 2) == 1


def test_not_found():
    assert binary_search([1, 2, 3], 5) == -1


def test_empty():
    assert binary_search([], 3) == -1