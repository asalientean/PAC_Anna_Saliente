"""
Tests per l'exercici 6 - fun_total_goals
"""

import unittest
import pandas as pd
import numpy as np
import sys
import os

# Afegir el directori src al path per poder importar els mòduls
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from exercises.ex6 import fun_total_goals


class TestFunTotalGoals(unittest.TestCase):
    """Test per a la funció fun_total_goals"""

    @classmethod
    def setUpClass(cls):
        """Carregar el dataset una vegada abans de tots els tests"""
        data_path = os.path.join(os.path.dirname(__file__), '../src/data/LaLiga_Matches.csv')
        cls.df = pd.read_csv(data_path)

    def test_fun_total_goals_returns_tuple(self):
        """Comprova que retorna una tupla de 3 enters"""
        result = fun_total_goals(self.df)
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 3)
        self.assertIsInstance(result[0], (int, np.integer))
        self.assertIsInstance(result[1], (int, np.integer))
        self.assertIsInstance(result[2], (int, np.integer))

    def test_fun_total_goals_values(self):
        """Comprova que els valors són positius i coherents"""
        home, away, total = fun_total_goals(self.df)
        self.assertGreater(home, 0)
        self.assertGreater(away, 0)
        self.assertEqual(home + away, total)

    def test_fun_total_goals_types(self):
        """Comprova que les columnes existeixen"""
        self.assertIn('FTHG', self.df.columns)
        self.assertIn('FTAG', self.df.columns)


if __name__ == '__main__':
    unittest.main()