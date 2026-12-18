from main import kurang, tambah


def test_tambah():
    assert tambah(1, 2) == 3


def test_tambah_negatif():
    assert tambah(-5, 2) == -3


def test_kurang():
    assert kurang(5, 3) == 2


def test_kurang_negatif():
    assert kurang(2, 5) == -3
