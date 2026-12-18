# Python stages

## Pick the interpreter on the execution side

Use the project launcher and its lockfile, venv, Conda prefix, container or kernel. Otherwise check the configured Python and then PATH. If no interpreter is specified, inspect the project's declared environment and nearby `.venv` or `venv` first. Prefer existing compatible environments. Resolve conflicts from project evidence, never by scanning the disk or silently switching interpreters. A venv executable lives under `Scripts/python.exe` on Windows or `bin/python` on POSIX. Do not resolve its symlink to the base Python.

Run the probe with each relevant candidate in the intended working directory. Use quoted arguments. Substitute the real path to the loaded skill and the project's actual imports. In PowerShell prefix a quoted executable with `&`.

```text
python "<skill>/scripts/python_environment.py"
python "<skill>/scripts/python_environment.py" csv pathlib
python "<skill>/scripts/python_environment.py" PIL.Image --distribution PIL.Image Pillow
conda run -p "<prefix>" python "<skill>/scripts/python_environment.py" numpy
```

- Verify `sys.executable`, version, platform, architecture, `sys.prefix` and `sys.base_prefix` in the actual process. A distinct base prefix usually indicates a virtual environment. A `conda-meta/` directory at the active prefix identifies Conda. For venv over Conda check both prefixes. Treat `VIRTUAL_ENV` and `CONDA_PREFIX` as hints. A shell, IDE or kernel may select a different interpreter.
- Inspect declared dependencies, source, optional branches, plugins and external tools. Pass trusted import names only. The helper imports real modules, which may execute their initialization code. It never installs packages. Its JSON is console diagnostics. Capture exit status and original errors. Redact private paths or secrets before sharing diagnostics. An empty module list checks only the interpreter.
- Map differing import and distribution names explicitly (e.g. `PIL.Image` to `Pillow`). Check imported paths for local shadowing. An installed distribution does not prove a successful import or that the loaded code came from it. Use `--exact IMPORT VERSION` only for a confirmed exact distribution version. For ranges and environment markers use existing project tooling. Do not compare versions lexicographically. A standard-library import usually has no distribution version.

## Block failures at the entry point

Use a project equivalent or embed the necessary functions and imports from [python_environment.py](../scripts/python_environment.py) directly into the stage's `code.txt`. Do not copy the helper's CLI, require the skill directory, or add another file to the module. For standard-library-only stages ordinary imports and the minimum runtime check suffice. Call before computation or output changes. Let failures propagate with a nonzero exit.

```python
# Example only, after embedding the check and require functions and imports.
require_python_environment(["PIL.Image"], distributions={"PIL.Image": "Pillow"})
```

`check_python_environment` returns per-module rows. `require_python_environment` raises on failures. Both accept `versions={"PIL.Image": "confirmed-version"}` keyed by import name. Interpret status in the active environment:

- `missing`: requested import or a parent was not found. Verify names, prefix, search path, activation and declarations before assuming an installation is needed.
- `load_error`: preserve the exception. Investigate missing transitive dependencies, shadowing, native libraries, ABI, architecture and permissions. Do not reinstall by default.
- `version_unknown`, `metadata_error`, `version_mismatch`: verify the distribution mapping, loaded path, lock and actual metadata. Report unavailable version evidence separately from a mismatch.

Restore only within authorization. Prefer existing lock and environment tools. With approval when required, identify distributions, versions, source, target interpreter and prefix, and use the same interpreter's `-m pip` only when consistent with project policy. Use the intended Conda environment for Conda projects. No global installs, environment copying, silent upgrades or uploads. Offline, use only verified compatible local sources. Restart stale kernels, recheck in a fresh process and continue authorized execution. Document relevant versions, invocation, preflight evidence and unresolved limits in the stage README.

## One portable entry point

Derive the root from `Path(__file__).resolve().parent` and use `root / "input"` and `root / "output"`. Create missing output when appropriate. Keep a guarded `main()` and explicit arguments. Do not change global cwd, inject project paths, assume a drive letter, parse README, or rely on an installed skill. Pass arguments as a list and use `sys.executable` for Python children. Handle encoding explicitly. See the [complete example](../assets/minimal/readme.md) and [large input rules](environment.md#large-inputs).

- Terminal: use the selected Python with `python "/path/to/code.txt"`. The interpreter accepts a Python script named `code.txt`. No rename or extra wrapper is needed.
- VS Code: select the interpreter, open a fresh integrated terminal and check its Python. Use the terminal command above. If a run button treats TXT as text, use the terminal.
- PyCharm: select the project interpreter. Use a Python run configuration with Script path pointing to `code.txt`, or run the same command in its terminal. Keep IDE metadata outside a four-entry stage.
- Jupyter/IPython: a cell may lack `__file__` and inherit kernel arguments. Select the correct kernel. Supply the saved script path explicitly, without pasting the stage into a cell or guessing the notebook directory.

```python
from pathlib import Path
import subprocess, sys

script = Path("/path/to/code.txt").expanduser().resolve(strict=True)
subprocess.run([sys.executable, str(script)], check=True)
```

For authorized verification, apply [relocation checks](environment.md#portable-execution). Start from an unrelated cwd with no old output. Test a detached copy, missing dependencies, version conflicts and input preservation. Inspect tables and figures. Distinguish actual IDE, kernel, CLI, and simulated environment coverage. A successful launch alone cannot prove correct results.
