# Viva preparation — nine AI modules

## 1. Knowledge-based systems
- A fact is a proposition currently accepted by the system; a rule maps premises to a conclusion.
- Disabling a rule prevents conclusions that depend on it.
- Limitation: rules cannot reason beyond encoded facts and rules.

## 2. Reasoning and knowledge representation
- Forward chaining is data-driven: fire enabled rules whose premises are known.
- A trace records the rule that derived each fact.
- A missing premise prevents the corresponding rule from firing; duplicate checks stop cycles.

## 3. Uninformed search
- BFS explores by depth and finds a fewest-edge route in an unweighted graph.
- DFS explores deeply and does not guarantee a shortest route.
- UCS expands the lowest accumulated cost and is optimal for nonnegative edge weights.
- Complexity: BFS/DFS O(V+E); heap-based UCS O((V+E) log V).

## 4. Informed and local search
- A* prioritizes f(n)=g(n)+h(n), where g is cost so far and h estimates remaining cost.
- With h=0, A* becomes UCS.
- An inadmissible overestimate can lose optimality; hill climbing can stop at a local optimum.

## 5. Game playing
- Minimax assumes both players choose rationally: MAX maximizes utility, MIN minimizes it.
- Alpha-beta pruning skips branches that cannot change the minimax decision.
- It preserves the minimax value; move ordering changes how many nodes are pruned.

## 6. Classical AI
- ELIZA-style systems match patterns and transform text; they do not understand language like a human.
- A symbolic solver parses a restricted grammar and applies algebraic transformations.
- Unsupported patterns should return a clear fallback rather than a guessed answer.

## 7. Learning and neural networks
- A neuron computes z=Wx+b and y=sigma(z).
- Gradient descent updates parameters in the direction that reduces loss.
- Learning rate controls step size; excessive values can destabilize training.
- A tiny XOR demonstration shows nonlinear learning but does not prove generalization.

## 8. Natural language processing
- Tokenization splits text into normalized tokens.
- Bag of Words counts terms; TF-IDF downweights terms appearing in many documents.
- Cosine similarity measures angle between vectors; if either vector is zero, return zero safely.
- Lexical similarity is not semantic understanding.

## 9. Recent trends and decision support
- Expected utility combines scenario probabilities and outcomes.
- Confidence is not automatically a calibrated probability.
- A logistics recommendation should expose constraints and route uncertain cases to human review.

## Cross-module viva prompts
- State the assumptions behind the algorithm you demonstrated.
- Explain the mathematical symbols and work one numerical example.
- Change an input live and explain why the result changed.
- Demonstrate an edge case: empty input, no path, missing fact, zero vector or unsupported syntax.
- Explain what the artifact cannot do and how you tested it.
