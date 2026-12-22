def test_nombre_empruntes(biblio): 
    assert biblio.nombre_empruntes() == 0 
    biblio.rechercher_par_isbn("978-2-07-036822-8").emprunter() 
    assert biblio.nombre_empruntes() == 1 
pytest
