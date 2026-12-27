import subprocess
import sys
import unittest
from pathlib import Path

import recherche_reglementation as rr


class TestEgovaCLI(unittest.TestCase):
    def test_load_db_and_articles(self):
        db = rr.load_db()
        self.assertIn("documents", db)
        self.assertGreater(len(db["documents"]), 0)
        articles = rr.load_articles()
        self.assertGreater(len(articles), 0)

    def test_cli_stats(self):
        script = Path(rr.__file__)
        res = subprocess.run(
            [sys.executable, str(script), "--stats"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res.returncode, 0)
        self.assertIn("STATISTIQUES GLOBALES", res.stdout)

    def test_cli_query_cybersecurite(self):
        script = Path(rr.__file__)
        res = subprocess.run(
            [sys.executable, str(script), "--query", "cybersécurité"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res.returncode, 0)
        self.assertIn("Nombre de documents trouvés", res.stdout)


if __name__ == "__main__":
    unittest.main()
