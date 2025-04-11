import unittest
from city_functions import city_country

class test_city_country(unittest.TestCase):

    def test_city_country(self):
        cidade_pais = city_country('santiago','chile')
        self.assertEqual(cidade_pais,'Santiago, Chile')

unittest.main()