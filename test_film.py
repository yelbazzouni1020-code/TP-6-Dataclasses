import unittest
from dataclasses import FrozenInstanceError

from film import Film, favoris_to_json


class TestFilm(unittest.TestCase):
    def setUp(self):
        self.film = Film("Le Parrain", "Francis Ford Coppola", 1972, 9.2)

    def test_immuable(self):
        with self.assertRaises(FrozenInstanceError):
            self.film.note = 5

    def test_json_aller_retour(self):
        self.assertEqual(Film.from_json(self.film.to_json()), self.film)

    def test_est_classique(self):
        self.assertTrue(Film("A", "B", 1999, 5).est_classique())
        self.assertFalse(Film("A", "B", 2000, 5).est_classique())

    def test_tri_par_note(self):
        autre = Film("A", "B", 2010, 7)
        self.assertEqual(sorted([self.film, autre]), [autre, self.film])

    def test_notes_limites(self):
        self.assertEqual(Film("A", "B", 2000, 0).note, 0.0)
        self.assertEqual(Film("A", "B", 2000, 10).note, 10.0)

    def test_note_hors_limites(self):
        for note in (-0.1, 10.1, float("nan")):
            with self.assertRaises(ValueError):
                Film("A", "B", 2000, note)

    def test_valeurs_nulles(self):
        for arguments in ((None, "B", 2000, 5), ("A", None, 2000, 5), ("A", "B", None, 5), ("A", "B", 2000, None)):
            with self.assertRaises(TypeError):
                Film(*arguments)

    def test_types_invalides(self):
        for arguments in ((1, "B", 2000, 5), ("A", "B", "2000", 5), ("A", "B", 2000, "5"), ("A", "B", 2000, True)):
            with self.assertRaises(TypeError):
                Film(*arguments)

    def test_texte_vide(self):
        with self.assertRaises(ValueError):
            Film("   ", "B", 2000, 5)

    def test_json_invalide(self):
        with self.assertRaises(ValueError):
            Film.from_json("pas du json")

    def test_favoris(self):
        self.assertEqual(favoris_to_json([]), "[]")
        self.assertIn("Le Parrain", favoris_to_json([self.film]))


if __name__ == "__main__":
    unittest.main()