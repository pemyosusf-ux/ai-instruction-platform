# TITAN-WORKFLOW | Local software checks

The original Python utility was tested with a newly added standard-library smoke test suite using synthetic local files. The utility itself is unchanged from the supplied research archive.

**Observed result:** 7 tests passed under Python 3.13.5 in an isolated temporary-directory workflow. No network requests or AI model calls were required.

| Check | Observed result |
| --- | --- |
| Initialize a record and reject overwriting it | Pass |
| Track an evidence file and independently compare its SHA-256 hash | Pass |
| Detect changed file contents | Pass |
| Detect a missing tracked file | Pass |
| Reject a quote that does not occur in the evidence | Pass |
| Detect a reference to an unregistered evidence ID | Pass |
| Keep open questions distinct from record integrity failures | Pass |

Reproduce these checks from the repository root:

```sh
python -m unittest discover -s tests -v
```

## Manual example

In a separate empty working directory, create a text file named `sample.txt` containing `Approved test total: 125`. Run the utility using its full path (replace `PATH_TO_TITAN` with the actual location):

```sh
python PATH_TO_TITAN/TITAN-WORKFLOW.py init --task "Synthetic evidence check"
python PATH_TO_TITAN/TITAN-WORKFLOW.py track sample.txt --id sample --quote 125
python PATH_TO_TITAN/TITAN-WORKFLOW.py check --json
```

The JSON report should show one evidence record and no integrity problems. If the tracked file is modified, a subsequent `check` should report the changed hash and exit with status 1.

## What these checks establish

They demonstrate bounded local software functionality, not the accuracy of all research findings, the truth of source URLs, model performance, product validation or a comprehensive security audit. A valid evidence record does not establish successful task completion. Actual artifacts and independent acceptance checks remain necessary.
