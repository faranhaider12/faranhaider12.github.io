"""Validate inline JavaScript and ensure key website anchors exist."""
from pathlib import Path
import re, subprocess, tempfile
html=Path("index.html").read_text(encoding="utf-8")
required=["id=\"ai-competition\"","id=\"modules\"","id=\"route-capstone\"","id=\"rubric\"","id=\"scorecard\"","id=\"contact\"","id=\"themeToggle\""]
missing=[x for x in required if x not in html]
if missing: raise SystemExit("Missing required site elements: "+", ".join(missing))
scripts=re.findall(r"<script(?:\s[^>]*)?>([\s\S]*?)</script>",html,re.I)
for i,script in enumerate(scripts):
    if not script.strip(): continue
    with tempfile.NamedTemporaryFile("w",suffix=".js",encoding="utf-8") as f:
        f.write(script); f.flush()
        p=subprocess.run(["node","--check",f.name],capture_output=True,text=True)
        if p.returncode:
            print(p.stderr); raise SystemExit(f"Inline script {i+1} failed JavaScript syntax check")
print(f"Validated {len(scripts)} inline script blocks and {len(required)} required page elements.")
