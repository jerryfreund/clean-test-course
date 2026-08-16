import unittest

from api.controllers import Tax

class TaxTests(unittest.TestCase):
  def test_SimpleTax(self):
    #Arrange
    subtotal = 15
    deliveryFee = 3.5
    #Act
    tax = Tax.calculate(subtotal, deliveryFee)
    #Assert
    self.assertEqual(tax, 1.53)
