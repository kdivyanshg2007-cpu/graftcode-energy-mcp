import random


class EnergyPriceCalculator:

    @staticmethod
    def get_price() -> int:
        return random.randint(100, 104)

    @staticmethod
    def calculate_bill(kwh_used: float) -> float:
        price_per_kwh = float(random.randint(100, 104))
        return kwh_used * price_per_kwh