from bibliotheque.persistance import charger, sauvegarder


def test_sauvegarder_et_charger(biblio, tmp_path):
    biblio.rechercher_par_isbn("978-2-07-036822-8").emprunter()
    fichier = tmp_path / "catalogue.json"

    sauvegarder(biblio, fichier)
    chargee = charger(fichier)

    assert len(chargee) == 3
    assert chargee.rechercher_par_isbn("978-2-07-036822-8").disponible is False
    assert chargee.rechercher_par_isbn("978-2-07-040850-4").disponible is True
