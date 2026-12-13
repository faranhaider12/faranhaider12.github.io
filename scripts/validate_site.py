"""Validate key site structure and inline JavaScript syntax before deployment."""
from pathlib import Path
import re, subprocess, tempfile
html=Path("index.html").read_text(encoding="utf-8")
required=["id=\"ai-competition\"","id=\"modules\"","id=\"route-capstone\"","id=\"rubric\"","id=\"scorecard\"","id=\"contact\"","id=\"themeToggle\"","id=\"moduleList\"","id=\"experimentLab\""]
missing=[x for x in required if x not in html]
if missing: raise SystemExit("Missing required site elements: "+", ".join(missing))
for i in range(1,10):
    if not list(Path("python").glob(f"module{i}_*.py")):
        raise SystemExit(f"Missing Python implementation for module {i}")
    if not list(Path("python").glob(f"test_module{i}_*.py")):
        raise SystemExit(f"Missing dedicated unit tests for module {i}")
if "surface('neural')" not in html or "surface('hill')" not in html:
    raise SystemExit("Both 3D visualization launchers must exist")
if "EXPERIMENT LAB · LIVE COMPARISON" not in html:
    raise SystemExit("Live comparison experiment lab is missing")
scripts=re.findall(r"<script(?:\s[^>]*)?>([\s\S]*?)</script>",html,re.I)
for i,script in enumerate(scripts):
    if not script.strip(): continue
    with tempfile.NamedTemporaryFile("w",suffix=".js",encoding="utf-8") as f:
        f.write(script); f.flush()
        p=subprocess.run(["node","--check",f.name],capture_output=True,text=True)
        if p.returncode:
            print(p.stderr); raise SystemExit(f"Inline script {i+1} failed JavaScript syntax check")
print(f"Validated {len(scripts)} inline script blocks, nine module implementations, nine dedicated test files and {len(required)} required page elements.")
