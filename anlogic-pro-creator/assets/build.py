import os
from pathlib import Path
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
stage = sys.argv[1]
if stage not in ("build", "synth"):
    raise SystemExit("Expected build or synth")
td = os.getenv("TD_EXE") or shutil.which("td_commands_prompt") or "E:/bin/td_commands_prompt.exe"
for folder in ("reports", "build", "output"):
    (root / folder).mkdir(exist_ok=True)
artifact = root / "build" / ("@TOP@.bit" if stage == "build" else "@TOP@_gate.db")
artifact.unlink(missing_ok=True)
log = root / "reports" / (stage + ".log")
with log.open("wb") as stream:
    result = subprocess.run([td, "-tcl"], cwd=root / "prj", stdout=stream,
                            stderr=subprocess.STDOUT,
                            input=f"set stage {stage}\nsource ../scripts/build.tcl\nexit\n".encode())
data = log.read_bytes()
print(log)
if (result.returncode or b"TD_FLOW_COMPLETE" not in data or b"ERROR:" in data
        or not artifact.exists() or not artifact.stat().st_size):
    print(data[-1800:].decode(errors="replace"))
    raise SystemExit(1)
if stage == "build":
    artifact = artifact.replace(root / "output" / artifact.name)
print(artifact)
