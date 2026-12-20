from dataclasses import dataclass, field
from datetime import date


@dataclass
class Batch:
    sku: str
    batch_no: str
    qty: int
    expiry: date
    reserved: int = 0

    @property
    def available(self):
        return self.qty - self.reserved


@dataclass
class Reservation:
    sku: str
    picks: list = field(default_factory=list)  # (batch_no, qty)
    confirmed: bool = False


class Warehouse:
    def __init__(self):
        self.batches = []

    def add_batch(self, sku, batch_no, qty, expiry):
        self.batches.append(Batch(sku, batch_no, qty, expiry))

    def reserve(self, sku, qty, today=None):
        today = today or date.today()
        candidates = [b for b in self.batches
                      if b.sku == sku and b.expiry >= today and b.available > 0]
        candidates.sort(key=lambda b: b.expiry)

        if sum(b.available for b in candidates) < qty:
            raise ValueError("not enough stock")

        reservation = Reservation(sku)
        remaining = qty
        for batch in candidates:
            if remaining == 0:
                break
            take = min(batch.available, remaining)
            batch.reserved += take
            reservation.picks.append((batch.batch_no, take))
            remaining -= take
        return reservation

    def release(self, reservation):
        if reservation.confirmed:
            raise ValueError("already confirmed")
        for batch_no, qty in reservation.picks:
            batch = self._find(reservation.sku, batch_no)
            batch.reserved -= qty
        reservation.picks = []

    def confirm_pick(self, reservation):
        if reservation.confirmed:
            raise ValueError("already confirmed")
        for batch_no, qty in reservation.picks:
            batch = self._find(reservation.sku, batch_no)
            batch.qty -= qty
            batch.reserved -= qty
        reservation.confirmed = True

    def _find(self, sku, batch_no):
        for batch in self.batches:
            if batch.sku == sku and batch.batch_no == batch_no:
                return batch
        raise KeyError(batch_no)


if __name__ == "__main__":
    wh = Warehouse()
    wh.add_batch("MILK-1L", "B102", 50, date(2027, 1, 20))
    wh.add_batch("MILK-1L", "B101", 30, date(2027, 1, 5))
    wh.add_batch("MILK-1L", "B100", 10, date(2026, 12, 1))  # expired

    order = wh.reserve("MILK-1L", 40, today=date(2026, 12, 20))
    print("Picks (FEFO):", order.picks)
    wh.confirm_pick(order)
    for b in wh.batches:
        print(b.batch_no, "qty:", b.qty, "reserved:", b.reserved)
