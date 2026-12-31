---
name: benchmark-checklist
description: "Validate a benchmark or measured speedup before reporting it or choosing an implementation."
---

# Benchmark checklist

State the claim, workload and metric. Read the harness to see what it times, counts and skips.

## Verify the work

- Confirm the timed region includes the work and consumes its result. Check outputs for correctness. Count errors, timeouts and retries, including failures that pass on retry.
- When comparing fault detection, run a clean control and introduce a known fault in a disposable copy of the system under test. Check which assertion caught it. A setup failure proves nothing about detection.
- For a requested ballpark, one verified run can suffice. Label it as a single observation. Use repeated runs to choose between options.

## Compare like with like

- Match inputs, concurrency, build mode, cache state and hardware. Check competing load and leave unrelated jobs running. Separate setup from steady state when both matter.
- Use representative settings for adoption decisions. If defaults are the question, measure those. Report exclusions and limit conclusions to the workload and configurations tested.
- Interleave trials to limit drift. Start with five runs per side or use the harness's sampling method. Report the count, median and range with units. If noise could explain the gap, use more trials or the harness's statistics before declaring a winner.

## Interpret the result

Check physical limits, load generator saturation and the share of total time the change could save. Removing a step that takes 10% of elapsed time can save at most that 10% if everything else stays equal. Measure the end-to-end path before claiming a user-visible speedup.

Separate the measured difference from its cause. To explain a bottleneck, profile separately from timed trials and trace it to source. If correctness, comparable work or repeatability remains uncertain, report the comparison as inconclusive and name the gap.
