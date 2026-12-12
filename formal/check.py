"""Build the Lean project and check the complete list of theorem dependencies."""
from pathlib import Path
import re
import subprocess

folder = Path(__file__).resolve().parent
allowed = {"propext", "Classical.choice", "Quot.sound"}

def run(*args):
    return subprocess.run(args, cwd=folder, check=True, text=True, stdout=subprocess.PIPE).stdout

def audit():
    names = set()
    for path in (folder / "QCoTrust").glob("*.lean"):
        text = path.read_text(encoding="utf-8")
        if re.search(r"\b(?:sorry|admit|axiom)\b", text):
            raise SystemExit(f"Unfinished proof or local axiom in {path.name}")
        names.update(re.findall(r"^theorem\s+(\w+)", text, re.M))
    requested = set(re.findall(r"^#print axioms (QCoTrust\.[\w.]+)",
                               (folder / "Audit.lean").read_text(), re.M))
    if not requested or {n.split(".")[-1] for n in requested} != names:
        raise SystemExit("Audit.lean must cover all theorems")
    report = run("lake", "env", "lean", "-DwarningAsError=true", "Audit.lean")
    print(report, end="")
    checked = set()
    for name, deps in re.findall(r"'(QCoTrust\.[\w.]+)' depends on axioms: \[([^\]]*)\]", report):
        unexpected = {a.strip() for a in deps.split(",")} - allowed
        if unexpected:
            raise SystemExit(f"Unexpected dependencies for {name}: {unexpected}")
        checked.add(name)
    checked.update(re.findall(r"'(QCoTrust\.[\w.]+)' does not depend on any axioms", report))
    if checked != requested:
        raise SystemExit(f"Missing or unexpected reports: {checked ^ requested}")
    print(f"Verified {len(checked)} Lean declarations with the standard axiom allowlist.")

if __name__ == "__main__":
    print(run("lake", "env", "lean", "--version"), end="")
    subprocess.run(["lake", "build"], cwd=folder, check=True)
    audit()
