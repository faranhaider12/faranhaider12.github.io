"""Module 2 — Forward-chaining inference engine.
Run: python module2_forward_chaining.py
"""
from dataclasses import dataclass
from typing import FrozenSet

@dataclass(frozen=True)
class Rule:
    name: str
    premises: FrozenSet[str]
    conclusion: str
    enabled: bool = True

def forward_chain(facts, rules):
    known = set(facts)
    trace = []
    changed = True
    while changed:
        changed = False
        for rule in rules:
            if rule.enabled and rule.premises <= known and rule.conclusion not in known:
                known.add(rule.conclusion)
                trace.append(f"{rule.name}: {sorted(rule.premises)} -> {rule.conclusion}")
                changed = True
    return known, trace

if __name__ == "__main__":
    rules = [
        Rule("R1", frozenset({"rain"}), "wet"),
        Rule("R2", frozenset({"wet", "cold"}), "slippery"),
    ]
    facts, trace = forward_chain({"rain", "cold"}, rules)
    print("Facts:", sorted(facts))
    print("Trace:", *trace, sep="\n")
