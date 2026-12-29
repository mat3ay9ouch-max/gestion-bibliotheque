from bibliotheque.main import main


def test_main_affichage(capsys):
    main()
    sortie = capsys.readouterr().out
    assert "=== Bibliothèque ===" in sortie
    assert "3 livres au catalogue" in sortie
    assert "Livres d'Albert Camus" in sortie
    assert "Recherche « peste »" in sortie
