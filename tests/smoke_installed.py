import importlib.metadata as metadata
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from envcheck import __version__, parse_env

dist = metadata.distribution("envcheck")
assert dist.version == "1.0.1" == __version__
assert dist.metadata["Requires-Python"] == ">=3.9"
assert dist.metadata.get_all("Requires-Dist") is None
files = {str(item) for item in dist.files or []}
top_levels = {
    name.split("/", 1)[0] for name in files
    if not name.endswith("/")
    and not name.split("/", 1)[0].endswith(".dist-info")
    and not name.startswith("../")
}
assert top_levels == {"envcheck"}, top_levels
entry_name = next(name for name in files if name.endswith("entry_points.txt"))
entry_points = dist.locate_file(entry_name).read_text(encoding="utf-8")
assert "envcheck = envcheck.cli:main" in entry_points

executable_name = "envcheck.exe" if os.name == "nt" else "envcheck"
root = Path(sys.executable).parent
candidates = [root / executable_name, root / "Scripts" / executable_name]
executable = next((path for path in candidates if path.is_file()), None)
assert executable is not None, candidates

env = os.environ.copy()
env["PYTHONIOENCODING"] = "cp1252:strict"
env["PYTHONUTF8"] = "0"
env["PYTHONPATH"] = ""


def run(*args, expected=0):
    result = subprocess.run(
        args, env=env, capture_output=True, text=True, encoding="utf-8",
    )
    assert result.returncode == expected, result.stderr
    return result


assert run(sys.executable, "-m", "envcheck", "--version").stdout.strip() == "envcheck 1.0.1"
assert run(str(executable), "--version").stdout.strip() == "envcheck 1.0.1"
assert "环境变量文件校验" in run(sys.executable, "-m", "envcheck", "--help").stdout

entry = parse_env('TOKEN="synthetic # value" # trailing comment')[0]
assert entry.value == "synthetic # value"
assert entry.quoted

with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    clean = base / "clean.env"
    clean.write_text('DB_HOST="localhost" # comment\n', encoding="utf-8")
    payload = json.loads(run(
        sys.executable, "-m", "envcheck", str(clean), "--require", "DB_HOST", "--json",
    ).stdout)
    assert payload["ok"]
    assert payload["keys"] == 1
    run(str(executable), str(clean), "--require", "DB_HOST", "--json")
    run(
        sys.executable, "-m", "envcheck", str(clean),
        "--require", "MISSING_KEY", expected=1,
    )
    malformed = base / "malformed.env"
    malformed.write_text('DB_HOST="unterminated\n', encoding="utf-8")
    rejected = run(
        sys.executable, "-m", "envcheck", str(malformed), "--json", expected=1,
    )
    assert rejected.stdout == ""
    assert "引号值未闭合" in rejected.stderr

print("envcheck installed smoke: OK")
