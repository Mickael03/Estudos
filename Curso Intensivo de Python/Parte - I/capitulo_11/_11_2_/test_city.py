import unittest
from city_functions import city_country

class test_city_country(unittest.TestCase):

    def test_city_country(self):
        resposta = city_country('santiago','chile')
        self.assertEqual(resposta,'Santiago, Chile')

    def test_city_country_population(self):
        resposta = city_country('santiago','chile',5000000)
        self.assertEqual(resposta,'Santiago, Chile - 5000000')

unittest.main()