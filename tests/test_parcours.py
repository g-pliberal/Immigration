"""Les règles du comparateur de parcours."""

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from immigration.pages import parcours as p  # noqa: E402


def _total(cle: str, genre: str):
    cas = next(c for c in p.CAS if c["cle"] == cle)
    return p.duree(next(c for c in cas["colonnes"] if c["genre"] == genre))


class Comparateur(unittest.TestCase):
    def test_chaque_etape_dit_d_ou_vient_sa_duree(self):
        for cas in p.CAS:
            for colonne in cas["colonnes"]:
                for etape in colonne["etapes"]:
                    self.assertTrue(etape["source"], etape["libelle"])

    def test_aucune_barre_n_est_ecretee(self):
        for cas in p.CAS:
            for colonne in cas["colonnes"]:
                self.assertLessEqual(p.duree(colonne) or 0, p.DUREE_MAX)

    def test_asile_les_delais_paralleles_ne_s_additionnent_pas(self):
        self.assertEqual(_total("asile", "constate"), 9)
        self.assertEqual(_total("asile", "garanti"), 8)
        self.assertEqual(_total("asile", "promesse"), 0.5)

    def test_le_gain_de_temps_annonce_dans_deux_cas_sur_cinq(self):
        """La page et la page Sources l'écrivent en toutes lettres."""
        gagnants = {c["cle"] for c in p.CAS
                    if _total(c["cle"], "constate")
                    > _total(c["cle"], "promesse")}
        self.assertEqual(gagnants, {"asile", "aide-soignante"})

    def test_un_delai_sans_terme_rend_le_total_indefini(self):
        self.assertIsNone(_total("ingenieur", "garanti"))


if __name__ == "__main__":
    unittest.main()
