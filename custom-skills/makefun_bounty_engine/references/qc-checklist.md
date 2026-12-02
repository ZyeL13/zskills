# Independent evaluation checklist

Ask every question below before you consider any bounty task complete. Work through the list as an independent evaluator, not as the author of the code.

## Evaluation questions

- [ ] Does the implementation actually work?

- [ ] Are all requirements satisfied?

- [ ] Are there hidden edge cases?

- [ ] Can another agent reproduce the result?

- [ ] Are there false claims or unverified assumptions?

- [ ] Can the solution be made simpler or more efficient?

- [ ] Does it meet the official judging criteria?

## Validation checks

- [ ] All available tests were run and their results were recorded.

- [ ] Edge cases were tested explicitly, including empty inputs, boundary values, and failure paths.

- [ ] Reproducibility and determinism were checked by running the solution more than once and comparing the outputs.

- [ ] The output format was validated against the exact format the specification requires.

- [ ] Memory use and execution time were checked against the limits in the specification.

- [ ] An independent code review was run against the specification rather than against the intent behind the code.

- [ ] The final result was compared against every judging criterion with evidence recorded for each one.

## Defect loop

- When the evaluation finds a defect, return to implementation and test again.

- Do not consider the task complete until the defect is fixed and retested.

- Do not mark untested assumptions as verified and distinguish verified results from assumptions in every report.
