#!/usr/bin/env python3
"""Retry-policy bench for flaky agent tools. Zero model calls.

Simulation, labeled as such: a tool call takes 0.4s. Each attempt fails
transiently with probability p. Half the failures are ambiguous: the tool
actually applied its side effect, then the response was lost (timeout after
commit). The other half failed before applying anything. Four harness
policies, 20,000 trajectories each per p:
  no_retry          one attempt
  blind_retry_3     up to 3 attempts, immediate, no idempotency key
  backoff_retry_3   up to 3 attempts, waits 1s then 2s, no key
  keyed_retry_3     up to 3 attempts, immediate, idempotency key dedupes
                    replays server-side, so an ambiguous retry cannot
                    double-apply
Scored: task success (effect applied at least once and a success response
seen), duplicate side effects, mean attempts, mean wall seconds.
"""
import json, os, random

ATTEMPT_S = 0.4

def run(policy, p, rng):
    attempts = 0; effects = 0; wall = 0.0; seen_success = False
    max_attempts = 1 if policy == "no_retry" else 3
    for i in range(max_attempts):
        if i and policy == "backoff_retry_3":
            wall += float(i)
        attempts += 1; wall += ATTEMPT_S
        if rng.random() >= p:
            if not (policy == "keyed_retry_3" and effects):
                effects += 1
            seen_success = True
            break
        if rng.random() < 0.5:
            if not (policy == "keyed_retry_3" and effects):
                effects += 1
    return seen_success, max(0, effects - 1), attempts, wall

def main():
    rng = random.Random(20261220)
    policies = ["no_retry", "blind_retry_3", "backoff_retry_3", "keyed_retry_3"]
    out = {"trajectories_per_cell": 20000, "attempt_seconds": ATTEMPT_S, "cells": {}}
    for p in (0.05, 0.2, 0.5):
        out["cells"][str(p)] = {}
        for policy in policies:
            succ = dup = att = 0; wall = 0.0; dup_traj = 0
            for _ in range(20000):
                s, d, a, w = run(policy, p, rng)
                succ += s; dup += d; att += a; wall += w; dup_traj += d > 0
            cell = {"success_pct": round(100 * succ / 20000, 2),
                    "dup_effects_per_1000": round(1000 * dup / 20000, 1),
                    "dup_trajectories_pct": round(100 * dup_traj / 20000, 2),
                    "mean_attempts": round(att / 20000, 3),
                    "mean_wall_s": round(wall / 20000, 3)}
            out["cells"][str(p)][policy] = cell
            print(p, policy, cell)
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "results.json"), "w"), indent=2)

if __name__ == "__main__":
    main()
