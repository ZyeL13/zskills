# Test-Driven Development

Use this workflow when implementing any feature or bugfix, before writing implementation code.

Write the test first. Watch it fail. Write minimal code to pass. Core principle: when you did not watch the test fail, you do not know whether it tests the right thing.

## When to use

Always use it for new features, bug fixes, refactoring, and behavior changes. The only exceptions need the user's agreement: throwaway prototypes, generated code, and configuration files. Thinking "skip TDD just this once" is rationalization. Stop.

## The iron law

No production code without a failing test first. When you wrote code before the test, delete it and start over. There are no exceptions: do not keep it as a reference, do not adapt it while writing tests, and do not look at it. Delete means delete. Implement fresh from tests.

## Red-green-refactor

The cycle runs: write a failing test, verify it fails correctly, write minimal code, verify it passes with the whole suite green, refactor while staying green, then move to the next test.

### Red: write a failing test

Write one minimal test showing what should happen. It covers one behavior, has a clear name, and uses real code with no mocks unless unavoidable.

Good, because the name is clear, it tests real behavior, and it tests one thing:

```typescript
test('retries failed operations 3 times', async () => {
  let attempts = 0
  const operation = () => {
    attempts++
    if (attempts < 3) throw new Error('fail')
    return 'success'
  }

  const result = await retryOperation(operation)

  expect(result).toBe('success')
  expect(attempts).toBe(3)
})
```

Bad, because the name is vague and it tests a mock instead of code:

```typescript
test('retry works', async () => {
  const mock = jest.fn()
    .mockRejectedValueOnce(new Error())
    .mockRejectedValueOnce(new Error())
    .mockResolvedValueOnce('success')
  await retryOperation(mock)
  expect(mock).toHaveBeenCalledTimes(3)
})
```

### Verify red: watch it fail

This step is mandatory and is never skipped. Run the test command, for example `npm test path/to/test.test.ts`, and confirm the test fails rather than errors, the failure message is the expected one, and it fails because the feature is missing rather than because of a typo.

When the test passes, you are testing existing behavior. Fix the test. When the test errors, fix the error and re-run until it fails correctly.

### Green: minimal code

Write the simplest code that passes the test. Do not add features, refactor other code, or improve beyond what the test requires.

Good, because it is just enough to pass:

```typescript
async function retryOperation<T>(fn: () => Promise<T>): Promise<T> {
  for (let i = 0; i < 3; i++) {
    try {
      return await fn()
    } catch (e) {
      if (i === 2) throw e
    }
  }
  throw new Error('unreachable')
}
```

Bad, because it is over-engineered with options no test requires, such as configurable retry counts, backoff strategies, and callbacks.

### Verify green: watch it pass

This step is mandatory. Run the test and confirm it passes, the other tests still pass, and the output is pristine with no errors or warnings. When the test fails, fix the code, not the test. When other tests fail, fix them now.

"Other tests" means the project's suite, not just your file. A green run of the test you wrote is not a green suite. Before you call the change done, run the project's test command, such as bare `pytest`, `npm test`, or `cargo test`, whatever the repo uses, even when your task named only one test file. A scope statement in your task bounds the deliverable, not your verification. Any failure that run shows, including one you did not cause, goes in your report by name. A red test you watched scroll past and did not mention is a report falsified by omission.

### Refactor: clean up

After green only, remove duplication, improve names, and extract helpers. Keep the tests green and do not add behavior. Then repeat with the next failing test for the next feature.

## Good tests

A good test is minimal, with one thing under test, and a name containing "and" means it should be split. A good test has a clear name that describes the behavior. A good test shows intent by demonstrating the desired API.

### Name the break

Before writing the test body, answer what production change should make this test fail, and whether that change is a bug or a decision. A test earns its place by catching a wrong branch, a missing side effect, a wrong argument, a boundary case, or a broken contract.

Derive expectations independently. Use literals and hand-checked fixtures. Table-driven tests with literal expected values are the preferred shape. An expectation computed by the code under test, or by its helpers, passes no matter what that code does. For example, comparing `buildSearchQuery({ tag: 'urgent' })` against the same builder's output is always true, while comparing it against the hand-derived literal `'tag:"urgent"'` actually tests something.

Do not write change detectors. When only intentional decisions can fail a test, such as a constant's value, exact message wording, or private structure, it fires on redesign and sleeps through bugs. Test the behavior that depends on the decision: not that a retry constant equals 5, but that a failing call is retried 5 times and the 6th attempt never happens.

Assert behavior, not text. Asserting that a script, skill, or config contains an exact line proves only that the source is the source. Run scripts against controlled inputs and assert outputs, side effects, or exit codes. Documents that instruct agents are tested by the consuming agent's behavior. Prose for humans earns no test at all.

Test your code, not the framework. Test the contract your code makes at its boundaries: the route you register, the query you emit, the payload you produce. Upstream mechanics are their maintainers' tests to write. When upstream behavior genuinely surprised you, write one narrow characterization test naming the assumption. The same boundary applies inside your code: constructors, getters, constants, and trivial forwarding earn tests only when they validate, normalize, default, derive, enforce, or cause side effects. Otherwise assert the first consumer-visible result that depends on them.

Gate before writing the test body: name the production change that would make this test fail. When you cannot name one, redesign around an observable behavior. When the answer is "the source text changed", run the artifact and assert its effects. When only intentional decisions can fail it, test the behavior that depends on the decision. Confirm the expected value is derived without the code under test, and replace it with a literal or hand-checked fixture when it reuses the code's logic or helpers.

### Exercise the real thing

The mock earns no assertions. A mock assertion passes when the mock is present and fails when it is absent, which says nothing about the component. Assert the real component's behavior. When the mock is what you are checking, unmock it or delete the assertion.

Mock at the right level. Learn every side effect of the real method before replacing it, mock the slow or external operation, and keep what the test depends on real. When unsure, run the test against the real implementation first and observe what actually needs to happen. A mock that swallows a config write that duplicate detection reads is wrong. Mocking only the slow server startup while the config write stays real is right.

Make doubles specific. When arguments, call counts, or ordering are part of the contract, assert them, because a fake that accepts anything verifies nothing. Give each branch, success, error, and malformed, its own fixture or spy, so the wrong branch cannot satisfy the expectation.

Mirror real data completely. Mock the complete structure as it exists in reality, with all documented fields, not just the ones your test reads. Partial mocks fail silently when downstream code reads an omitted field: the test passes while integration breaks.

Production classes carry production methods only. Cleanup that only tests need lives in test utilities, never as a `destroy()` method on the production class. Ask whether the method is called only from tests, and whether the class owns the resource's lifecycle. Wrong answers mean it belongs in a test utility.

Prefer real components over complex mocks. When mock setup outgrows the test logic, when mocks miss methods the real components have, or when tests break when the mock changes, switch to an integration test with real components.

Gate before adding a mock or test helper: list the real method's side effects, keep the ones the test depends on real, and mock the slow or external level below them. Mock responses mirror the complete real structure. A method only tests call lives in test utilities, not production. When you are about to assert on the mock itself, unmock it or delete the assertion.

### Tests ship with the implementation

The TDD cycle, failing test, minimal implementation, refactor, is what "complete" means. Ship the tests the behavior needs and only those: trivial code and human prose earn none, and a test written to satisfy process costs maintenance forever.

### The mutation check

Before finishing, mentally mutate the production code. At least one test should fail for each realistic mutation: a wrong constant or argument, a wrong branch handler, a missing state change or side effect, an empty or default return, or missing validation for zero, empty, nil, unauthorized, or malformed input. A mutation nothing catches marks the behavior as unprotected, or the test as tautological.

### Warning signs

- Setup and assertion share the same object, guaranteeing equality.
- The test can fail only through a panic, crash, or missing selector.
- The test fails on every intentional change and never on accidental breakage.
- Expected values are hidden behind loops, builders, or helpers.
- The test greps source text, or asserts a removed symbol stays removed.
- The test would still matter when only the framework remained.
- The test exists for coverage and checks no side effect or outcome.
- An assertion checks a mock test ID, or fails when you remove the mock.
- A method is called only from test files.
- Mock setup is more than half the test, or you cannot explain why the mock is needed.
- Mocking "just to be safe".

## Common rationalizations

- "Too simple to test" means simple code breaks, and the test takes 30 seconds.
- "I will test after" means tests written after pass immediately, which proves nothing. They may test the wrong thing, test the implementation instead of the behavior, or miss the edge case you forgot. You never watched it fail, so you never proved it can catch the bug.
- "Tests after achieve the same goals" is wrong, because tests after answer "what does this do?" while tests first answer "what should this do?" Tests written after are biased by the code you already wrote: you verify the cases you remembered, not the ones you would have discovered.
- "Already manually tested" means manual testing is ad hoc, with no record of what you covered, no way to re-run it when the code changes, and easy forgotten cases under pressure. Automated tests run the same way every time.
- "Deleting hours of work is wasteful" is the sunk cost fallacy. The time is already spent either way. The real choice is rewriting with TDD at high confidence versus keeping code you cannot trust and bolting tests on after at low confidence.
- "Keep as reference, write tests first" means you will adapt it, which is testing after. Delete means delete.
- "Need to explore first" is fine. Throw away the exploration and start with TDD.
- "Test hard means design unclear" means you should listen to the test. Hard to test means hard to use.
- "TDD will slow me down" is backwards. TDD catches bugs before commit, prevents regressions, and lets you refactor without fear. Shortcuts mean debugging in production, which is slower.
- "Existing code has no tests" means you are improving it. Add tests for the existing code.

## Red flags: stop and start over

Code before test, test after implementation, a test that passes immediately, not being able to explain why a test failed, tests added "later", rationalizing "just this once", "I already manually tested it", "tests after achieve the same purpose", "it is about spirit not ritual", "keep as reference" or "adapt existing code", "already spent hours, deleting is wasteful", "TDD is dogmatic, I am being pragmatic", and "this is different because..." All of these mean you delete the code and start over with TDD.

## Example: bug fix

Bug: an empty email is accepted.

Red, write the test:

```typescript
test('rejects empty email', async () => {
  const result = await submitForm({ email: '' })
  expect(result.error).toBe('Email required')
})
```

Verify red by running the tests and seeing the failure: expected 'Email required', got undefined.

Green, write the minimal fix:

```typescript
function submitForm(data: FormData) {
  if (!data.email?.trim()) {
    return { error: 'Email required' }
  }
  // ...
}
```

Verify green by running the tests and seeing them pass. Refactor by extracting validation for multiple fields when needed.

## Verification checklist

Before marking work complete, confirm every item:

- Every new function and method has a test.
- You watched each test fail before implementing.
- Each test failed for the expected reason, meaning the feature was missing, not a typo.
- You wrote minimal code to pass each test.
- All tests pass.
- Output is pristine, with no errors or warnings.
- Tests use real code, with mocks only when unavoidable.
- Edge cases and errors are covered.

When you cannot check all boxes, you skipped TDD. Start over.

## When stuck

- When you do not know how to test, write the wished-for API, write the assertion first, and ask the user.
- When the test is too complicated, the design is too complicated. Simplify the interface.
- When you must mock everything, the code is too coupled. Use dependency injection.
- When test setup is huge, extract helpers. When it is still complex, simplify the design.

## Debugging integration

When a bug is found, write a failing test reproducing it, follow the TDD cycle, and let the test prove the fix and prevent regression. Never fix bugs without a test. See [systematic-debugging.md](systematic-debugging.md).
