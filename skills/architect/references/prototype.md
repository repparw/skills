# Test the deciding assumption

Write down the question and a stopping condition before building. For an unclear interaction, pick one task the user can try. For a disputed implementation, choose an input or workload that would make the alternatives behave differently.

- Build the thinnest disposable slice that can answer the question. Use a fixture or local sandbox and a shared input. Keep production code and real accounts untouched.
- If the user requests competing builds, give each candidate a distinct constraint and isolated output. Agree on the observation before anyone sees another solution. A single probe is enough when it can rule out one design.
- Run the same scenario for each. Record the observable difference, what was simulated, and which assumptions remain. If both results look identical, check that the scenario exercises the disputed behavior.

Return the evidence and a recommendation. Keep requested demos accessible. Clean up your own scratch state once it is no longer needed. Treat production integration as a separate decision.
