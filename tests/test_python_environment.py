"""Exercise the Python probe and a detached stage without network or package installs."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import venv

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / "scripts/python_environment.py"


class PythonEnvironmentTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="python preflight ")
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")
        self.env.pop("PYTHONHOME", None)
        self.env.pop("PYTHONPATH", None)

    def invoke(self, *args, python=sys.executable):
        return subprocess.run([python, "-B", *args], cwd=self.base, env=self.env,
                              capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=60)

    def probe(self, *args, expected=0, python=sys.executable):
        result = self.invoke(HELPER, *args, python=python)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def fixture(self):
        self.env["PYTHONPATH"] = str(self.base)
        package = self.base / "portable_fixture"
        package.mkdir()
        (package / "__init__.py").write_text("", encoding="utf-8")
        info = self.base / "stage_fixture-2.1.dist-info"
        info.mkdir()
        (info / "METADATA").write_text(
            "Metadata-Version: 2.1\nName: stage-fixture\nVersion: 2.1\n", encoding="utf-8")
        return package

    def test_real_import_and_distinct_distribution(self):
        self.fixture()
        result = self.probe("csv", "portable_fixture", "--distribution",
                            "portable_fixture", "stage-fixture", "--exact",
                            "portable_fixture", "2.1")
        self.assertEqual([r["status"] for r in result["packages"]], ["ok", "ok"])
        self.assertEqual(result["packages"][1]["version"], "2.1")
        self.assertEqual(Path(result["packages"][1]["path"]).parent,
                         self.base / "portable_fixture")

    def test_missing_and_broken_imports_are_distinct(self):
        package = self.fixture()
        (package / "broken.py").write_text("import unavailable_dependency_xyz_137\n",
                                          encoding="utf-8")
        result = self.probe("missing_stage_xyz_137", "portable_fixture.broken",
                            "csv", expected=1)["packages"]
        self.assertEqual([r["status"] for r in result], ["missing", "load_error", "ok"])
        self.assertIn("unavailable_dependency_xyz_137", result[1]["detail"])

    def test_version_unknown_and_mismatch(self):
        self.fixture()
        result = self.probe("portable_fixture", "csv", "--distribution",
                            "portable_fixture", "stage-fixture", "--exact",
                            "portable_fixture", "3", "--distribution", "csv",
                            "unavailable-dist-xyz137", "--exact", "csv", "0", expected=1)
        self.assertEqual([r["status"] for r in result["packages"]],
                         ["version_mismatch", "version_unknown"])

    def test_reject_undeclared_version(self):
        result = self.invoke(HELPER, "csv", "--exact", "undeclared", "1")
        self.assertEqual(result.returncode, 2)
        self.assertIn("declared modules", result.stderr)

    def test_block_then_recover_in_fresh_process(self):
        embedded = HELPER.read_text(encoding="utf-8").split("def main():")[0]
        script = self.base / "code.txt"
        script.write_text(embedded + 'require_python_environment(["portable_fixture"])\n'
                          'print("ANALYSIS_STARTED")\n', encoding="utf-8")
        failed = self.invoke(script)
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn("Python preflight failed", failed.stderr)
        self.assertNotIn("ANALYSIS_STARTED", failed.stdout)
        self.fixture()
        recovered = self.invoke(script)
        self.assertEqual(recovered.returncode, 0, recovered.stderr)
        self.assertIn("ANALYSIS_STARTED", recovered.stdout)

    def test_venv_and_relocated_standalone_example(self):
        env_dir = self.base / "clean venv"
        venv.EnvBuilder(with_pip=False).create(env_dir)
        python = env_dir / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        self.env["CONDA_PREFIX"] = str(self.base / "stale prefix")
        self.env.pop("VIRTUAL_ENV", None)
        info = self.probe("csv", python=python)["python"]
        self.assertEqual(info["environment"], "venv")
        self.assertEqual(Path(info["prefix"]).resolve(), env_dir)
        self.assertEqual(info["activation"]["CONDA_PREFIX"], "different")
        stage = self.base / "moved Ω" / "renamed stage"
        shutil.copytree(ROOT / "assets/minimal", stage, ignore=shutil.ignore_patterns("output"))
        result = self.invoke("-I", stage / "code.txt", python=python)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual({p.name for p in stage.iterdir()},
                         {"code.txt", "readme.md", "input", "output"})
        self.assertEqual({p.name for p in (stage / "output").iterdir()},
                         {"summary.tsv", "means.svg"})
        self.assertFalse((self.base / "output").exists())

    def test_conda_prefix_fixture_without_activation_variable(self):
        (self.base / "conda-meta").mkdir()
        self.env.pop("CONDA_PREFIX", None)
        result = self.invoke("-c", "import runpy,sys; "
                             "probe=runpy.run_path(sys.argv[1]); "
                             "sys.prefix=sys.base_prefix=sys.argv[2]; "
                             "print(probe['python_environment']()['environment'])",
                             HELPER, self.base)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "conda")


if __name__ == "__main__":
    unittest.main()
