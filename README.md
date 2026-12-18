# Anlogic_Pro_Creator

为 Codex 提供安路 Tang Dynasty 工程生成技能。沿用 [ZYNQ_Pro_Creator](https://github.com/lx8863/ZYNQ_Pro_Creator) 的目录命名和 TB_ 约定，生成可仿真、可综合的 EG4S20BG256 八路流水灯工程。

## 安装

在 Windows PowerShell 中执行以下命令。若已设置 CODEX_HOME，请将安装目录改为该路径下的 skills。

```powershell
git clone https://github.com/lx8863/Anlogic_Pro_Creator.git
cd Anlogic_Pro_Creator
Copy-Item -Recurse .\anlogic-pro-creator "$HOME\.codex\skills\anlogic-pro-creator"
```

新开 Codex 会话，输入以下请求。

> 使用 $anlogic-pro-creator 在当前目录创建 LedDemo，运行 ModelSim 自检并生成 bit 文件。

## 命令行使用

生成器仅依赖 Python 3.9+ 标准库。编译需要安装 TD 并配置可用的许可证。将 td_commands_prompt.exe 加入 PATH，或设置 TD_EXE。仿真需要 PATH 中可找到 vsim。

```powershell
python .\anlogic-pro-creator\scripts\create_project.py .\LedDemo
cd LedDemo
$env:TD_EXE = 'E:\bin\td_commands_prompt.exe'
python scripts/build.py synth
python scripts/build.py build
vsim -c -do "do sim/run.do; quit -f"
code .
```

在 VS Code 按 **Ctrl+Shift+B** 执行完整构建。按 **Ctrl+Shift+F8** 启动 ModelSim 波形仿真。通过“终端 → 运行任务”选择单独综合或 ModelSim 波形仿真。构建直接启动独立 TD Tcl 进程，可与已有的 Codex MCP 会话并用。

## 工程布局

| 路径 | 用途 |
| --- | --- |
| rtl/LedDemo.v | 顶层，与工程文件夹同名 |
| sim/TB_LedDemo.v、sim/run.do | 缩短分频周期，自检复位状态和八次移位回绕 |
| constraints/LedDemo.adc | 引脚约束 |
| prj/LedDemo.al | TD 工程 |
| scripts/build.py、scripts/build.tcl | 调用 TD、综合、布局布线和位流生成 |
| .vscode/tasks.json | VS Code 任务 |
| ip/、build/ | IP 预留目录和中间数据库 |
| reports/、output/ | 日志、面积报告和最终位流 |

目录名使用英文字母或下划线开头，可包含数字，避免 Verilog 关键字。重复生成遇到已有目标文件会停止。明确需要重置模板时可加 `--force`，会覆盖对应源码、约束、工程及任务配置。添加 RTL 文件后需同步更新 .al 源文件列表与 sim/run.do。

## 验证范围

Windows 下使用 TD 5.6.5 SP3、EG4S20BG256 验证了综合到位流生成。ModelSim 自检成功时输出 `PASS TB_LedDemo`。构建失败时 output 保留上次成功的位流，最新状态见 reports/build.log。

引脚沿用 EG4S20 流水灯示例，CLK 为 R7，低有效复位为 A9，LED 从低位到高位依次为 B14、B15、B16、C15、C16、E13、E16、F16，电平标准为 LVCMOS33。默认每 500 万个时钟周期移位一次。其他板卡请核对原理图。模板未设置板级时序约束，尚未验证上板运行。

## VS Code 仿真快捷键

Windows 下首次生成工程时，脚本会在 VS Code 默认用户配置的 keybindings.json 中添加一次快捷键。使用 --no-shortcut 可跳过。请直接打开生成的工程文件夹，并确保 vsim 在 PATH 中。

工程的 .vscode/settings.json 中的自定义标记 "anlogic.modelsim" 为 true 时快捷键生效。VS Code 可能提示该设置未注册。若已有同名快捷键、配置包含 JSONC 注释或使用其他配置文件，请在“首选项：打开键盘快捷方式(JSON)”中检查冲突后手动加入以下条目。

```json
{"key":"ctrl+shift+f8","command":"workbench.action.tasks.runTask","args":"Anlogic: ModelSim","when":"config.anlogic.modelsim"}
```

旧工程可将 .vscode/tasks.json 中原 ModelSim 任务的 label 改为 Anlogic: ModelSim，并在工作区设置中添加上述标记。
