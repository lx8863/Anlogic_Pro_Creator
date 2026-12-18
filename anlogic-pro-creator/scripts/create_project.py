"""Create a self-contained EG4S20BG256 project."""
import argparse
import json
import os
from pathlib import Path
import re

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def tasks(top):
    entries = []
    for mode in ("build", "synth"):
        entries.append(dict(label=f"TD {mode} {top}", type="process", command="python",
                            args=["scripts/build.py", mode],
                            group=dict(kind="build", isDefault=mode == "build"),
                            problemMatcher=[]))
    entries.append(dict(label="Anlogic: ModelSim", type="process", command="vsim",
                        args=["-do", "do sim/run.do"], problemMatcher=[]))
    return json.dumps(dict(version="2.0.0", tasks=entries), indent=2)


def install_shortcut():
    if not os.getenv("APPDATA"):
        return
    path = Path(os.environ["APPDATA"]) / "Code/User/keybindings.json"
    binding = dict(key="ctrl+shift+f8", command="workbench.action.tasks.runTask",
                   args="Anlogic: ModelSim", when="config.anlogic.modelsim")
    try:
        if not path.parent.is_dir():
            print("VS Code profile unavailable. Add manually:", json.dumps(binding))
            return
        entries = json.loads(path.read_text(encoding="utf-8-sig")) if path.exists() else []
        if binding in entries:
            return
        if not isinstance(entries, list) or any(
                item.get("key", "").lower() == binding["key"] for item in entries):
            print("Check existing shortcuts before adding:", json.dumps(binding))
            return
        entries.append(binding)
        with path.open("w" if path.exists() else "x", encoding="utf-8") as stream:
            stream.write(json.dumps(entries, ensure_ascii=False, indent=2) + "\n")
    except (OSError, ValueError, AttributeError, TypeError) as error:
        print("Cannot update shortcuts:", error, "Add manually:", json.dumps(binding))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--no-shortcut", action="store_true")
    args = parser.parse_args()
    root = args.target.resolve()
    top = root.name
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", top):
        parser.error("Choose a simple Verilog identifier for the folder name")
    templates = {
        f"rtl/{top}.v": "top.v",
        f"sim/TB_{top}.v": "tb.v",
        f"prj/{top}.al": "project.al",
        "scripts/build.tcl": "build.tcl",
        "scripts/build.py": "build.py",
        "sim/run.do": "run.do",
    }
    files = {path: (ASSETS / src).read_text(encoding="utf-8").replace("@TOP@", top)
             for path, src in templates.items()}
    pins = {"CLK": "R7", "RSTn": "A9"}
    for index, pin in enumerate("B14 B15 B16 C15 C16 E13 E16 F16".split()):
        pins[f"LED_Out[{index}]"] = pin
    files[f"constraints/{top}.adc"] = "".join(
        f"set_pin_assignment {{{port}}} {{LOCATION = {pin}; IOSTANDARD = LVCMOS33;}}\n"
        for port, pin in pins.items())
    files[".vscode/tasks.json"] = tasks(top) + "\n"
    files[".vscode/settings.json"] = '{"anlogic.modelsim": true}\n'
    for path in files:
        dest = root / path
        if not dest.resolve().is_relative_to(root) or dest.is_symlink():
            parser.error(f"Unsafe destination: {dest}")
        if dest.exists() and (not args.force or not dest.is_file()):
            parser.error(f"Existing target: {dest}")
    for folder in ("ip", "build", "reports", "output"):
        (root / folder).mkdir(parents=True, exist_ok=True)
    for path, content in files.items():
        dest = root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("w" if args.force else "x", encoding="utf-8") as stream:
            stream.write(content)
        print(dest)
    if not args.no_shortcut:
        install_shortcut()


if __name__ == "__main__":
    main()
