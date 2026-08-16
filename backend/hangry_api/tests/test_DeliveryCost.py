import unittest
from types import SimpleNamespace

from api.controllers import Delivery

class DeliveryCostTests(unittest.TestCase):
  def test_LotsOfItems(self):
    #Arrange
    order = [
      SimpleNamespace(quantity=5),
      SimpleNamespace(quantity=5),
      SimpleNamespace(quantity=5),
    ]
    delivery_distance = 6
    #Act
    cost = Delivery.calculate(order,delivery_distance)
    #Assert
    self.assertEqual(cost, 7.5)

  def test_MiddleOfTheRoadItems(self):
    #Arrange
    order = [
      SimpleNamespace(quantity=2),
      SimpleNamespace(quantity=2),
      SimpleNamespace(quantity=2),
    ]
    delivery_distance = 4
    #Act
    cost = Delivery.calculate(order,delivery_distance)
    #Assert
    self.assertEqual(cost, 5)

  def test_LittleItems(self):
    #Arrange
    order = [SimpleNamespace(quantity=2)]
    delivery_distance = 2
    #Act
    cost = Delivery.calculate(order,delivery_distance)
    #Assert
    self.assertEqual(cost, 3.5)
