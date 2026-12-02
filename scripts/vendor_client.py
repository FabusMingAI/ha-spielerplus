"""Import or verify the pinned client bundle. Never downloads during HA setup."""

import argparse
import ast
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "custom_components/spielerplus/_vendor/spielerplus_client"
LOCK = TARGET.parent / "client-lock.json"


def hashes(directory):
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(directory.glob("*.py"))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Clean spielerplus-mcp checkout to import")
    args = parser.parse_args()
    if args.source:
        source = args.source.resolve()
        if subprocess.check_output(["git", "-C", str(source), "status", "--porcelain"], text=True).strip():
            parser.error("Source checkout must be clean and committed")
        revision = subprocess.check_output(["git", "-C", str(source), "rev-parse", "HEAD"], text=True).strip()
        package = source / "packages/client/spielerplus_client"
        TARGET.mkdir(parents=True, exist_ok=True)
        for old in TARGET.glob("*.py"):
            old.unlink()
        for path in package.glob("*.py"):
            shutil.copy2(path, TARGET / path.name)
        shutil.copy2(source / "LICENSE", TARGET.parent / "LICENSE")
        (TARGET.parent / "__init__.py").write_text('"""Pinned third-party code; use scripts/vendor_client.py to update."""\n')
        LOCK.write_text(json.dumps({
            "repository": "https://github.com/FabusMingAI/spielerplus-mcp",
            "revision": revision,
            "version": ast.literal_eval(next(node.value for node in ast.parse((package / "__init__.py").read_text()).body if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == "__version__" for target in node.targets))),
            "sha256": hashes(TARGET),
        }, indent=2) + "\n")
    lock = json.loads(LOCK.read_text())
    if hashes(TARGET) != lock["sha256"]:
        raise SystemExit("Client bundle differs from its lock; import a reviewed source commit")
    print(f"Client {lock['version']} verified ({lock['revision']})")


if __name__ == "__main__":
    main()
