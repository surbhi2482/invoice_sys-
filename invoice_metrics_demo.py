# invoice_metrics_demo.py

from dataclasses import dataclass
from typing import List


@dataclass
class Item:
    name: str
    price: float
    quantity: int


# 1) Subtotal
def calculate_subtotal(items: List[Item]) -> float:
 
    if items is None:
        raise ValueError("items cannot be None")

    subtotal = 0.0
    for it in items:
        if it is not None:
            if it.quantity != 0:
                if it.price != 0.0:
                    # At this point, both are non-zero; now ensure both positive
                    if it.quantity > 0 and it.price > 0.0:
                        subtotal += it.price * it.quantity
                    else:
                        raise ValueError(f"price and quantity must be positive for {it.name!r}")
                # else: zero price -> treat as free item; skip calculation
            # else: zero quantity -> skip calculation
        else:
            raise ValueError("item cannot be None")
    return subtotal


# 2) Discount
def apply_discount(subtotal: float, discount_rate: float) -> float:

    if subtotal == 0.0:
        return 0.0

    if discount_rate != 0.0:
        if 0.0 < discount_rate < 1.0:
            discount = subtotal * discount_rate
            # Safety clamp (not strictly necessary but good practice)
            if discount > subtotal:
                discount = subtotal
            return subtotal - discount
        else:
            raise ValueError("discount_rate must be between 0 and 1 (exclusive)")
    return subtotal


# 3) Tax
def calculate_tax(amount: float, tax_rate: float) -> float:
 
    if amount == 0.0:
        return 0.0

    if tax_rate != 0.0:
        if tax_rate > 0.0:
            return amount * tax_rate
        else:
            raise ValueError("tax_rate must be >= 0.0")
    return 0.0


# 4) Orchestrator — calls the other three (fan-out = 3)
def generate_invoice_total(items: List[Item], discount_rate: float, tax_rate: float) -> float:

    if items is None:
        raise ValueError("items cannot be None")
    if discount_rate < 0.0:
        raise ValueError("discount_rate must be >= 0.0")
    if tax_rate < 0.0:
        raise ValueError("tax_rate must be >= 0.0")

    subtotal = calculate_subtotal(items)
    discounted_amount = apply_discount(subtotal, discount_rate)
    tax = calculate_tax(discounted_amount, tax_rate)
    total = discounted_amount + tax
    return round(total, 2)


if __name__ == "__main__":
    # Example with some zeros to exercise the guards:
    demo_items = [
        Item("Widget", price=10.0, quantity=2),
        Item("Freebie", price=0.0, quantity=5),  # zero price -> skipped
        Item("Sample", price=5.0, quantity=0),   # zero quantity -> skipped
    ]
    print("Total:", generate_invoice_total(demo_items, discount_rate=0.10, tax_rate=0.20))
