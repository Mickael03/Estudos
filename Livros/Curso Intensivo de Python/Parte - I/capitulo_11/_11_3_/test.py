import unittest
from _11_3_ import Employee

''' Sem o uso do método SetUp()
class TestEmployee(unittest.TestCase):

    def test_give_default_raise(self):
        self.funcionario = Employee('Guto','Luto',5000)
        self.assertEqual(self.funcionario.give_raise(),10000)

    def test_give_custom_raise(self):
        self.funcionario = Employee('Guto','Luto',5000)
        self.assertEqual(self.funcionario.give_raise(100),5100)

    def setUp(self):
        self.funcionario_ = Employee('Nickael', 'Mateus', 5)
'''
#Com usor do método setUp()
class TestEmployee(unittest.TestCase):

    def setUp(self):
        self.funcionario = Employee('Nickael', 'Mateus', 5000)

    def test_give_default_raise(self):
        self.funcionario.give_raise()
        self.assertEqual(self.funcionario.salario,10000)

    def test_give_custom_raise(self):
        self.funcionario.give_raise(100)
        self.assertEqual(self.funcionario.salario,5100)

unittest.main()