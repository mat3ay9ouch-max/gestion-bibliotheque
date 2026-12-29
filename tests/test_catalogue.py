def test_nombre_empruntes(biblio):
    assert biblio.nombre_empruntes() == 0
    biblio.rechercher_par_isbn("978-2-07-036822-8").emprunter()
    assert biblio.nombre_empruntes() == 1


def test_len_et_nombre_disponibles(biblio):
    assert len(biblio) == 3
    assert biblio.nombre_disponibles() == 3


def test_rechercher_par_isbn_absent(biblio):
    assert biblio.rechercher_par_isbn("000-0-00-000000-0") is None


def test_rechercher_par_auteur(biblio):
    resultats = biblio.rechercher_par_auteur("albert camus")
    assert len(resultats) == 2


def test_rechercher_par_titre(biblio):
    resultats = biblio.rechercher_par_titre("peste")
    assert len(resultats) == 1
    assert resultats[0].titre == "La Peste"


def test_supprimer_existant(biblio):
    assert biblio.supprimer("978-2-07-036822-8") is True
    assert len(biblio) == 2
    assert biblio.rechercher_par_isbn("978-2-07-036822-8") is None


def test_supprimer_absent(biblio):
    assert biblio.supprimer("000-0-00-000000-0") is False
    assert len(biblio) == 3
