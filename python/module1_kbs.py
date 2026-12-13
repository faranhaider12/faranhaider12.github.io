"""Module 1 — Rule-based decision system.
Run: python module1_kbs.py
"""
def reorder_decision(stock: float, demand: float, rule_enabled: bool = True) -> str:
    if stock < 0 or demand < 0:
        raise ValueError("stock and demand must be non-negative")
    if not rule_enabled:
        return "No decision: rule disabled"
    return "Reorder" if stock < demand else "Do not reorder"

if __name__ == "__main__":
    for case in [(18, 25, True), (30, 20, True), (18, 25, False)]:
        print(case, "=>", reorder_decision(*case))
