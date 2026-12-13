"""Module 1 — Rule-based knowledge system. Run: python module1_kbs.py"""
from dataclasses import dataclass
@dataclass(frozen=True)
class Decision:
    result: str
    trace: tuple[str, ...]
def decide(stock: float, demand: float, rule_enabled: bool = True) -> Decision:
    if stock < 0 or demand < 0: raise ValueError("stock and demand must be non-negative")
    if not rule_enabled: return Decision("No decision: rule disabled", ("Rule disabled; no conclusion derived.",))
    if stock < demand:
        return Decision("Reorder", (f"Fact: stock={stock:g}", f"Fact: demand={demand:g}", f"Check: {stock:g} < {demand:g} is TRUE", "Rule fired: IF stock < demand THEN reorder"))
    return Decision("Do not reorder", (f"Check: {stock:g} < {demand:g} is FALSE", "Reorder conclusion not derived."))
def reorder_decision(stock: float, demand: float, rule_enabled: bool = True) -> str:
    return decide(stock, demand, rule_enabled).result

def main() -> None:
    for case in ((18,25,True),(30,20,True),(18,25,False)):
        result=decide(*case); print(case, "=>", result.result); print("  "+" | ".join(result.trace))
if __name__ == "__main__": main()
