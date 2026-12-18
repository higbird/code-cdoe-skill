"""Python stage preflight. Use the selected interpreter. No installs or network probes."""
import argparse
import importlib
from importlib import metadata
import json
import os
from pathlib import Path
import platform
import sys


def python_environment():
    """Report the running process. Activation variables alone are not proof."""
    prefix = Path(sys.prefix)
    base = Path(sys.base_prefix)
    venv = prefix != base or hasattr(sys, "real_prefix")
    conda = (prefix / "conda-meta").is_dir()
    info = {
        "executable": sys.executable,
        "version": platform.python_version(),
        "platform": sys.platform,
        "machine": platform.machine(),
        "prefix": str(prefix),
        "base_prefix": str(base),
        "environment": "venv" if venv else "conda" if conda else "python",
        "conda_base": (base / "conda-meta").is_dir(),
        "cwd": str(Path.cwd()),
        "activation": {},
    }
    for key in ("VIRTUAL_ENV", "CONDA_PREFIX"):
        hint = os.environ.get(key)
        if hint:
            info["activation"][key] = (
                "matches" if Path(hint).resolve() == prefix.resolve() else "different"
            )
    return info


def check_python_environment(modules, *, distributions=None, versions=None):
    """Check explicit imports. Both mappings are keyed by Python import name."""
    if isinstance(modules, str):
        raise TypeError("Pass an iterable of import names, not one string")
    modules = list(modules)
    distributions = distributions or {}
    versions = versions or {}
    if (any(not isinstance(m, str) or not all(p.isidentifier() for p in m.split("."))
            for m in modules) or len(set(modules)) != len(modules)):
        raise ValueError("Expected unique dotted import names")
    for mapping in (distributions, versions):
        if set(mapping).difference(modules) or any(
            not isinstance(v, str) or not v.strip() for v in mapping.values()
        ):
            raise ValueError("Provide nonempty values for declared modules only")

    results = []
    for name in modules:
        dist = distributions.get(name, name.split(".")[0])
        row = dict(module=name, distribution=dist, version=None, path=None,
                   status="ok", detail="")
        results.append(row)
        try:
            row["version"] = metadata.version(dist)
        except metadata.PackageNotFoundError:
            pass  # Standard library and local modules may have no distribution.
        except Exception as exc:
            row.update(status="metadata_error", detail=f"{type(exc).__name__}: {exc}")

        try:
            module = importlib.import_module(name)
            row["path"] = getattr(module, "__file__", None)
        except Exception as exc:
            missing = (isinstance(exc, ModuleNotFoundError) and exc.name
                       and (name == exc.name or name.startswith(exc.name + "."))
                       and row["version"] is None)
            row.update(status="missing" if missing else "load_error",
                       detail=f"{type(exc).__name__}: {exc}")
            continue

        if row["status"] == "ok" and name in versions:
            if row["version"] is None:
                row.update(status="version_unknown", detail=f"No metadata for {dist}")
            elif row["version"] != versions[name]:
                row.update(status="version_mismatch", detail=f"Required: {versions[name]}")
    return results


def require_python_environment(modules, *, distributions=None, versions=None):
    """Fail before analysis if any import or declared exact version check fails."""
    results = check_python_environment(modules, distributions=distributions, versions=versions)
    failures = [r for r in results if r["status"] != "ok"]
    if failures:
        details = "\n".join(
            f"{r['module']}: {r['status']} (found {r['version']}) {r['detail']}"
            for r in failures
        )
        raise RuntimeError("Python preflight failed:\n" + details)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modules", nargs="*", help="Trusted Python import names")
    parser.add_argument("--distribution", nargs=2, action="append", default=[],
                        metavar=("IMPORT", "DIST"), help="Example: --distribution PIL Pillow")
    parser.add_argument("--exact", nargs=2, action="append", default=[],
                        metavar=("IMPORT", "VERSION"), help="Exact installed distribution version")
    args = parser.parse_args()
    for option in (args.distribution, args.exact):
        if len(dict(option)) != len(option):
            parser.error("Specify each mapping only once per import")
    try:
        rows = check_python_environment(args.modules, distributions=dict(args.distribution),
                                        versions=dict(args.exact))
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps({"python": python_environment(), "packages": rows}, indent=2))
    return int(any(row["status"] != "ok" for row in rows))


if __name__ == "__main__":
    raise SystemExit(main())
