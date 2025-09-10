from dataclasses import dataclass

@dataclass
class Order:
    side: str   # 'buy' or 'sell'
    qty: float
    price: float | None = None

class PaperBroker:
    def __init__(self, cash=10000.0):
        self.cash = cash
        self.position = 0
        self.log = []

    def place_order(self, order: Order):
        self.log.append(order)
        return {"status": "ok", "order": order}
