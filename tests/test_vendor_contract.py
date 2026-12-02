"""Validate the HACS bundle, compatibility imports and lock."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import spielerplus_client

ROOT = Path(__file__).parents[1]

def test_tests_use_bundled_client():
    assert Path(spielerplus_client.__file__).resolve().is_relative_to(ROOT / "custom_components/spielerplus/_vendor")

def test_bundle_matches_pinned_modules():
    vendor = ROOT / "custom_components/spielerplus/_vendor"
    lock = json.loads((vendor / "client-lock.json").read_text())
    assert spielerplus_client.__version__ == lock["version"]
    assert len(lock["revision"]) == 40
    assert {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (vendor / "spielerplus_client").glob("*.py")} == lock["sha256"]

def test_validator_detects_tampered_bundle(tmp_path):
    import shutil
    shutil.copytree(ROOT / "custom_components", tmp_path / "custom_components")
    (tmp_path / "scripts").mkdir()
    shutil.copy2(ROOT / "scripts/vendor_client.py", tmp_path / "scripts/vendor_client.py")
    target = tmp_path / "custom_components/spielerplus/_vendor/spielerplus_client/events.py"
    target.write_text(target.read_text() + "\n# changed\n")
    result = subprocess.run([sys.executable, str(tmp_path / "scripts/vendor_client.py")], capture_output=True, text=True)
    assert result.returncode != 0
    assert "differs from its lock" in result.stderr
