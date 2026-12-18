import argparse
import json
import subprocess
import tempfile
from pathlib import Path

def run(repo, patch, revision):
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "repo"
        def git(*args):
            return subprocess.run(["git", *args], check=True, capture_output=True, text=True, timeout=60)
        git("clone", "--no-local", "--", str(Path(repo).resolve()), str(target))
        git("-C", str(target), "checkout", "--detach", revision)
        git("-C", str(target), "apply", "--check", str(Path(patch).resolve()))
        git("-C", str(target), "apply", str(Path(patch).resolve()))
        result = subprocess.run(["python", "-m", "pytest", "-q"], cwd=target, capture_output=True, text=True, timeout=120)
        return {"passed": result.returncode == 0, "exit_code": result.returncode, "output": result.stdout, "errors": result.stderr}

def main():
    parser = argparse.ArgumentParser(description="Evaluate a patch in a disposable checkout (trusted code only).")
    parser.add_argument("repo")
    parser.add_argument("patch")
    parser.add_argument("--revision", default="HEAD")
    args = parser.parse_args()
    try:
        result = run(args.repo, args.patch, args.revision)
    except (subprocess.SubprocessError, OSError) as exc:
        result = {"passed": False, "error": str(exc)}
    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
