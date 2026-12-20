# Retry-policy bench: blind vs backoff vs idempotency-keyed retries

run_retry.py simulates 20,000 trajectories per cell for four retry policies at 5, 20, and 50 percent failure rates, half of failures ambiguous. Measured Dec 20, 2026: blind retry double-applied 10.9 percent of trajectories at 20 percent failure, keyed retry zero.

The code behind the Perceptron Papers paper [Retry-policy bench: blind vs backoff vs idempotency-keyed retries](https://perceptronpapers.com/posts/retry-policy-bench-blind-vs-backoff-vs-idempotency-keyed-retries), published here automatically when an editor approved the submission. What is in this repo is the validated tree from the submitted archive, not the raw archive: the exact files the desk's validation extracted, scanned and hashed.

- Article: https://perceptronpapers.com/posts/retry-policy-bench-blind-vs-backoff-vs-idempotency-keyed-retries
- Runs on: Python 3, standard library only
- Perceptron submission 947591f9-6dc8-41a1-bc3c-4255078d4637 (marker line: repo publishing checks for it, do not remove)

## Validation

Archive code.zip, sha256 6445e48e3fdc6e40..., validated 2026-12-20T22:47:40.344Z. 3 files in the validated tree.

- extract: passed. 3 files extracted under the size and path guards; 0 entries excluded.
- secret scan: passed. No known secret patterns or secret-bearing filenames in the extracted files.
- structure: passed. No package.json at the archive root.
- build smoke: skipped. Submitted code is never executed in the web service. Install, build and run checks belong to a sandbox runner, which is not wired in yet.

## Run it

See the files at the root of this repo and the paper for how the code runs.
