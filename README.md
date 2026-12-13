# Faran Haider | AI Digital Artifact Lab

The existing portfolio homepage now includes an integrated AI Digital Artifact Competition Lab. The site remains a static GitHub Pages project; no paid API or server is required for the browser demonstrations.

## Run locally
Open `index.html` or run `python -m http.server 8000` and visit `http://localhost:8000`.

## Main website
- `index.html`: existing portfolio, profile image, contact form, nine module laboratories, experiment panels, 100-mark judging rubric, submission checklist, scorecard, viva guidance and logistics route capstone.
- `assets/`: profile images used by the existing homepage.
- `python/`: companion command-line implementations and unit tests.
- `docs/viva-notes.md`: viva preparation across all nine modules.
- `references.html`: references.
- `ai-assistance.html`: AI assistance declaration.

## Nine modules
1. Knowledge-based decision rules.
2. Forward-chaining inference.
3. BFS, DFS and Uniform-Cost Search.
4. A* and hill climbing / objective visualization.
5. Minimax and alpha-beta pruning.
6. Pattern-based classical AI and restricted symbolic equation solving.
7. Trainable small neural network on XOR.
8. Tokenization, Bag of Words, TF-IDF and cosine similarity.
9. Logistics decision support with confidence threshold and human review.

## Python examples and tests
Run all examples with Python 3:
`python -m unittest discover -s python -p 'test_*.py' -v`

The browser-based algorithms and the Python companion examples are separate implementations. Run the tests before making claims about correctness. The 3D objective surface loads pinned Three.js 0.160.0 only when requested; other demonstrations remain local and do not require an API key.
