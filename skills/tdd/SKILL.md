---
name: tdd
description: "Only on explicit request. Develop a feature or regression fix test-first."
disable-model-invocation: true
---

# Test-driven development

Use only when the user requests test-first work. Repeat for one observable behavior at a time.

1. Choose the smallest example through the public interface. For a regression, reproduce the reported trigger in the nearest suitable test suite. Make intermittent failures deterministic where possible.
2. Run the test before editing production code. Confirm it fails at the intended assertion. If it passes or fails during setup, check the reproduction and the assertion first.
3. Make the smallest change that satisfies the contract. Rerun the test and nearby checks. Preserve existing assertions unless the expected behavior changed and you can explain why.
4. Refactor with the suite green. Consider related cases after the focused test passes.

If a durable regression test would require brittle mocks, production state or disproportionate setup, use the closest faithful check, such as a focused script or manual reproduction.

Report the failing check, the failure it caught and the passing runs. If you could not demonstrate the original failure, explain why and what you verified instead.
