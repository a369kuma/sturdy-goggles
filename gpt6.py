from typing import List, Dict, Any 

class ShippingStrategy:
    def __init__(self, protocol):
        self.protocol = protocol

    def calculate_cost(self, weight: float) -> float: ...

class StandardShipping:
    def __init__(self, protocol):
        self.protocol = protocol    

    def calculate_cost(self, weight: float) -> float:
        base = 5.00
        per_kg = 1.25
        return base + (per_kg * weight, 2)

class ExpressShipping:
    def __init__(self, protocol):
        self.protocol = protocol

    def calculate_cost(self, weight: float) -> float:
        base = 15.00
        per_kg = 3.00
        return base + (per_kg * weight, 2)

class FreeShipping:
    def __init__(self, protocol):
        self.protocol = protocol

    def calculate_cost(self, weight: float) -> float:
        return 0.00

class Cart:
    def __init__(self, Shipping_strategy: ShippingStrategy):
        self.items: List[Dict[str, Any]] = []
        self.shipping_strategy = Shipping_strategy
