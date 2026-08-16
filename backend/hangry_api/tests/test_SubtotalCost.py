import unittest
from types import SimpleNamespace

from api.controllers import Subtotal

class SubtotalCostTests(unittest.TestCase):
  def test_SimpleCost(self):
    #Arrange
    order = [
      SimpleNamespace(quantity=5, item=SimpleNamespace(price=1.0)),
      SimpleNamespace(quantity=5, item=SimpleNamespace(price=1.0)),
      SimpleNamespace(quantity=5, item=SimpleNamespace(price=1.0)),
    ]
    #Act
    cost = Subtotal.calculate(order)
    #Assert
    self.assertEqual(cost, 15)

  def test_ComplexCost(self):
    #Arrange
    order = [
      SimpleNamespace(quantity=2, item=SimpleNamespace(price=3.5)),
      SimpleNamespace(quantity=1, item=SimpleNamespace(price=4.5)),
    ]
    #Act
    cost = Subtotal.calculate(order)
    #Assert
    self.assertEqual(cost, 11.5)
