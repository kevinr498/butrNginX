"""Verify build reproducibility and capability rejection on local fixtures."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
BUTR = shutil.which(os.environ.get("BUTR", "butr"))
if not BUTR:
    raise SystemExit("Set BUTR to the compatible butr compiler executable")
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory() as tmp:
    td = Path(tmp)
    shutil.copytree(ROOT / "src", td / "src")
    source = td / "src"
    def build(out):
        return subprocess.run([BUTR, "build", "main.butr", "-o", str(out)],
                              cwd=source, capture_output=True, text=True)
    first = td / "first"
    second = td / "second"
    for result in [build(first), build(second)]:
        assert result.returncode == 0, result.stderr
    assert sha(first) == sha(second) == sha(ROOT / "build/butrNginX")
    assert json.loads((td / "first.assets.json").read_text()) == json.loads((td / "second.assets.json").read_text())
    # A different port grant does not authorize this program.
    (source / "butr.toml").write_text('[security]\ndefault = "deny"\n[network.inbound]\ntcp = [18085]\n')
    rejected = td / "rejected"
    result = build(rejected)
    assert result.returncode != 0 and not rejected.exists()
    assert "SEC-" in result.stderr, result.stderr
    # Restore the manifest and remove an asset: build must not silently succeed.
    shutil.copyfile(ROOT / "src/butr.toml", source / "butr.toml")
    (source / "styles.css").unlink()
    missing = td / "missing"
    assert build(missing).returncode != 0 and not missing.exists()
print("6 build, determinism and capability assertions passed")
