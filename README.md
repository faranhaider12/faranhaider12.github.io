# Faran Haider | AI Digital Artifact Lab

A static, browser-first learning and demonstration site for exploring AI concepts through interactive computational artifacts. The existing portfolio remains the homepage; the nine laboratories are integrated into that same site.

## Run locally
- Open `index.html`, or run `python -m http.server 8000` from the repository root and visit `http://localhost:8000`.
- Core algorithms run in JavaScript. No backend, API key, account or paid service is required.
- Optional 3D views load pinned Three.js 0.160.0 from jsDelivr and need an internet connection.

## Structure
- `index.html`: portfolio, profile image, contact email, nine laboratories, experiment comparisons, route capstone, rubric, scorecard and submission checklist.
- `assets/`: profile image assets.
- `python/`: companion implementations and module-specific unit tests.
- `docs/viva-notes.md`: five viva prompts and answers for each module.
- `references.html`: textbooks and technical documentation.
- `ai-assistance.html`: declaration template to complete accurately before submission.
- `scripts/validate_site.py`: validates required elements, implementations, tests and inline JavaScript.
- `.github/workflows/validate.yml`: runs validation and Python tests on pushes to `main`.

## Module map
1. Knowledge-based systems — editable stock/demand facts and IF–THEN decision rule.
2. Reasoning and knowledge representation — forward chaining, toggleable facts/rules and inference trace.
3. Uninformed search — BFS, DFS and uniform-cost search with editable non-negative edge costs.
4. Informed and local search — A* heuristic choices, hill climbing and lazy-loaded 3D objective surface.
5. Game playing — tic-tac-toe, minimax and alpha-beta node-count comparison.
6. Classical AI — constrained ELIZA-style patterns and restricted linear-equation solver.
7. Learning and neural networks — trainable XOR network, parameter controls, loss/accuracy and 2D/3D probability views.
8. Natural language processing — tokenization, BoW, TF-IDF and cosine similarity.
9. Recent trends — deterministic logistics decision support with confidence threshold and human review.

## Python examples and tests
Each module has a runnable `python/moduleN_*.py` file and a dedicated `test_moduleN_*.py` file. From the repository root:

```bash
python -m unittest discover -s python -p 'test_*.py' -v
```

The Python and browser implementations are companion implementations, not one shared runtime. Inspect both before relying on a result.

## Rubric mapping
- Course coverage (18): nine module lessons.
- Mathematical foundations (15): equations, symbol guides and worked examples.
- Algorithmic implementation (20): browser algorithms, pseudocode, complexity notes and Python companions.
- Interactive artifacts (20): search tools, game, ANN workbench, NLP vectors and two 3D views.
- Experiments (10): side-by-side scenario metrics and explicit limitations.
- Design/usability (7): responsive layout, keyboard focus, navigation and consistent black/red visual system.
- Innovation (5): editable logistics route optimization capstone.
- Presentation/viva (5): scorecard, judging procedure and viva notes.

This mapping describes repository features; it is not an independent judging score or a guarantee of competition results.
