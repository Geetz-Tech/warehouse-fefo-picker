# Warehouse FEFO Picker

Small Python project I built to understand how warehouse picking should work when expiry dates matter.

In food, pharma and FMCG warehouses, picking the wrong batch means wastage. FEFO means First Expiry, First Out — the batch expiring first should be picked first.

## What it does

- Adds stock batches with expiry dates
- Reserves stock for an order using FEFO order
- Skips expired batches
- Releases a reservation if the order is cancelled
- Confirms picking and deducts stock once

## Run

```bash
python3 fefo_picker.py
python3 -m unittest
```

## Why I built this

I work on ERP and warehouse systems. This is a small, clean version of one real problem from that world — batch reservation without double-picking the same stock.

More notes are in `notes.md`.

— Geetha
