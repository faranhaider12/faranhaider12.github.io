# Viva notes — nine AI modules

Use these prompts for practice. Explain the reasoning in your own words and demonstrate the corresponding artifact live.

## 1. Knowledge-based systems
1. **What is a fact?** A stored statement or value accepted as an input to the rule system.
2. **What is a production rule?** An IF–THEN statement that derives a conclusion when its premises are satisfied.
3. **Why separate facts and rules?** It makes the knowledge base inspectable and lets inputs change without rewriting inference.
4. **What happens when a rule is disabled?** That rule cannot derive its conclusion, even when its premises are true.
5. **What are the limitations?** Missing, stale or conflicting facts can produce poor recommendations; this example does not model uncertainty or supplier constraints.

## 2. Reasoning and knowledge representation
1. **What is forward chaining?** A data-driven process that repeatedly fires rules whose premises are known.
2. **What does the inference trace show?** Which enabled rule added each new fact.
3. **What is a fixed point?** A state where another full rule pass derives no additional facts.
4. **Why check duplicate facts?** It prevents repeated derivations and helps terminate cyclic rule sets.
5. **What if a premise is missing?** The corresponding rule does not fire, so dependent conclusions are not added.

## 3. Uninformed search
1. **How does BFS choose nodes?** It expands the shallowest unexpanded node first.
2. **What does DFS prioritize?** It follows a branch deeply before backtracking.
3. **What does UCS minimize?** Accumulated path cost, assuming non-negative edge costs.
4. **Can BFS find the cheapest weighted route?** Not generally; it minimizes edge count, not total weight.
5. **How should no-path input be handled?** Return an explicit no-path result rather than inventing a route.

## 4. Informed and local search
1. **What is the A* evaluation function?** f(n)=g(n)+h(n), combining cost so far and estimated remaining cost.
2. **What happens when h(n)=0?** A* reduces to uniform-cost search.
3. **Why does heuristic admissibility matter?** It does not overestimate remaining optimal cost, supporting optimality under standard conditions.
4. **What is hill climbing?** A local method that repeatedly moves to a better neighboring point.
5. **Why can hill climbing fail?** It can stop at a local optimum, plateau or ridge and does not guarantee a global optimum.

## 5. Game playing
1. **What does MAX do?** Selects the action with the highest backed-up utility.
2. **What does MIN do?** Selects the action with the lowest utility for MAX.
3. **What does alpha-beta pruning remove?** Branches that cannot affect the final minimax choice.
4. **Does pruning change the minimax value?** No; it reduces evaluated nodes while preserving the value.
5. **Why does move ordering matter?** Good ordering can expose cutoffs earlier and reduce the number of nodes searched.

## 6. Classical AI
1. **How does an ELIZA-style program respond?** It matches limited input patterns and builds a response template.
2. **Does pattern matching imply language understanding?** No; it only recognizes patterns covered by its rules.
3. **What is symbolic computation?** Manipulating formal symbols according to explicit transformation rules.
4. **Which equations does the included solver support?** A restricted one-variable linear form such as 2x+4=10.
5. **What should happen with unsupported input?** Explain the supported format and avoid guessing.

## 7. Learning and neural networks
1. **What does a neuron compute?** A weighted sum plus bias, passed through an activation such as sigmoid.
2. **What does the learning rate control?** The step size used when updating parameters.
3. **What is loss?** A numeric measure of prediction error for the chosen objective.
4. **What is gradient descent?** Updating parameters in the direction that locally reduces loss.
5. **Does success on four XOR examples prove generalization?** No; the tiny demonstration explains training mechanics only.

## 8. Natural language processing
1. **What is tokenization?** Splitting text into normalized tokens such as words.
2. **What does Bag of Words retain?** Term counts while ignoring word order.
3. **What is document frequency?** The number of documents containing a term.
4. **Why use TF-IDF?** To reduce the influence of terms that occur in many documents.
5. **What does cosine similarity measure?** Angle-based similarity of vectors, not semantic equivalence.

## 9. Recent trends and applications
1. **What is decision support?** Organizing inputs and constraints into a recommendation for a person to review.
2. **Why cap a proposed order by capacity?** The recommendation must respect the operational constraint.
3. **What does the confidence threshold do?** It routes low-confidence proposals for human review.
4. **Is the capstone a trained forecasting model?** No; it is a deterministic simulation using a supplied forecast.
5. **Why keep a human in the loop?** Inputs, forecasts and assumptions may be incomplete or wrong, so consequential proposals need review.
