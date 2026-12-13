# Viva preparation notes — Modules 1–3

## Module 1: Knowledge-based systems
- **What is a fact?** A proposition currently accepted by the system.
- **What is a rule?** A conditional mapping from premises to a conclusion.
- **What happens when a rule is disabled?** Its conclusion cannot be derived through that rule.
- **What is a limitation?** Rule-based systems only reason over encoded facts and rules.

## Module 2: Reasoning and representation
- **What is forward chaining?** Data-driven inference that repeatedly fires rules whose premises are known.
- **Why track a trace?** It explains which rules produced derived facts.
- **What if a premise is missing?** The rule does not fire.
- **How does the engine stop?** It reaches a fixed point where no enabled rule adds a new fact.

## Module 3: Uninformed search
- **BFS?** Explores by increasing depth and finds a fewest-edge path in an unweighted graph.
- **DFS?** Explores one branch deeply before backtracking; it does not guarantee a shortest path.
- **UCS?** Expands the lowest accumulated path cost; with non-negative costs it finds an optimal path.
- **Why can BFS differ from UCS?** BFS minimizes edge count, while UCS minimizes total weight.
- **What is an expanded node?** A node removed from the frontier and processed.
- **What edge case matters?** Empty frontiers mean no path; negative costs are rejected by UCS.
