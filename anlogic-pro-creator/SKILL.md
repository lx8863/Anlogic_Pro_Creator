---
name: anlogic-pro-creator
description: Create or regenerate Anlogic Tang Dynasty (安路 TD) EG4S20BG256 Verilog projects with ADC pin constraints, a self-checking ModelSim testbench and VS Code synthesis and bitstream tasks. Use for 安路工程初始化、EG4S20 流水灯工程 or TD project scaffolding.
---

# Anlogic Pro Creator

Resolve the requested target folder. Use its basename exactly as the top and prefix it with TB_ for simulation. Pick a simple non-keyword Verilog identifier matching [A-Za-z_][A-Za-z0-9_]*. If the user gave only a project name, create it below the current directory.

Run with Python 3.9+ from the skill directory, passing the absolute target path.

```powershell
python scripts/create_project.py "<target>"
```

Respect existing files. Use --force only for explicit replacement of generated files, including RTL and constraints. For an existing design, merge the needed changes instead of regenerating over user edits.

The starter uses a rotating eight-bit LED register. CLK is R7, active-low RSTn is A9 and the LED pins follow the EG4S20BG256 run_led example. Check the board schematic for any other pinout. For another device adapt the .al, ADC and import_device together before building. Keep the TD-specific UsedInP&R spelling in the template.

Open the generated folder as the VS Code root. For verification run these commands from that folder when the respective tools are available.

```powershell
vsim -c -do "do sim/run.do; quit -f"
python scripts/build.py build
```

Require PASS TB_<top> in the simulation transcript. Check the build exit status, reports/build.log and a fresh output/<top>.bit. A failed build preserves the last successful bitstream. Report skipped checks and relevant warnings. For synthesis alone run python scripts/build.py synth. The build invokes TD directly and requires no MCP server.

On Windows the generator installs Ctrl+Shift+F8 in the default VS Code profile
for the Anlogic: ModelSim task. Open the generated folder as workspace root.
The workspace setting anlogic.modelsim enables the binding. Use --no-shortcut
to skip profile changes. If the generator reports a conflict or JSONC, preserve
existing bindings and show the suggested entry. Verify the task and binding match.
