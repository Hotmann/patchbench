import subprocess
from patchbench.__main__ import run

def test_patch_fixes_regression(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    def git(*args):
        subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)
    git("init")
    git("config", "user.email", "test@example.com")
    git("config", "user.name", "Test")
    (repo / "test_math.py").write_text("def test_add():\n    assert 1 + 1 == 3\n")
    git("add", ".")
    git("commit", "-m", "fixture")
    (repo / "test_math.py").write_text("def test_add():\n    assert 1 + 1 == 2\n")
    patch = tmp_path / "fix.patch"
    patch.write_bytes(subprocess.check_output(["git", "diff"], cwd=repo))
    git("restore", ".")
    assert run(repo, patch, "HEAD")["passed"]
    assert "== 3" in (repo / "test_math.py").read_text()
