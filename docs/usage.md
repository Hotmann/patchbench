# Running PatchBench

Install Python 3.12 and Git, then run:

    pip install -r requirements.txt
    python -m patchbench /path/to/repo /path/to/fix.patch --revision HEAD

The target must be a local Git repository with a pytest suite and available dependencies. The runner clones it into a temporary directory, checks and applies the patch, and reports the test exit status as JSON.

For trusted fixtures only. A temporary checkout is not a security sandbox. Candidate code can execute arbitrary commands and alter tests; do not treat a passing result as proof of correctness. Independent immutable tests and hardened isolation are future work.

Docker build:

    docker build -t patchbench .
    docker run --rm --network none --cap-drop ALL -v /path/to/fixtures:/fixtures:ro patchbench /fixtures/repo /fixtures/fix.patch

The initial runner supports Python only. TypeScript and Jest support are planned.
