# Systematic Debugging

Use this workflow when encountering any bug, test failure, or unexpected behavior, before proposing fixes.

Core principle: always find the root cause before attempting fixes. Symptom fixes are failure. The iron law is no fixes without root cause investigation first. When you have not completed Phase 1, you cannot propose fixes.

## When to use

Use this for any technical issue: test failures, bugs in production, unexpected behavior, performance problems, build failures, and integration issues. Use it especially under time pressure, when "just one quick fix" seems obvious, when you already tried multiple fixes, when a previous fix did not work, and when you do not fully understand the issue. Do not skip it when the issue seems simple, when you are in a hurry, or when someone wants it fixed now. Systematic debugging is faster than thrashing.

## The four phases

Complete each phase before proceeding to the next.

### Phase 1: root cause investigation

Before attempting any fix, work through these steps.

1. Read error messages carefully. Do not skip past errors or warnings. They often contain the exact solution. Read stack traces completely and note line numbers, file paths, and error codes.
2. Reproduce consistently. Ask whether you can trigger it reliably, what the exact steps are, and whether it happens every time. When it is not reproducible, gather more data and do not guess.
3. Check recent changes. Ask what changed that could cause this: git diff, recent commits, new dependencies, config changes, and environmental differences.
4. Gather evidence in multi-component systems. When the system has multiple components, such as a pipeline feeding a build feeding a signing step, or an API feeding a service feeding a database, add diagnostic instrumentation before proposing fixes. For each component boundary, log what data enters the component, log what data exits the component, verify environment and config propagation, and check state at each layer. Run once to gather evidence showing where it breaks, then analyze the evidence to identify the failing component, then investigate that specific component. Log only whether a secret is set or unset, never its value.
5. Trace data flow. When the error is deep in the call stack, trace backward: where does the bad value originate, what called this with the bad value, and keep tracing up until you find the source. Fix at the source, not at the symptom. See the root-cause tracing section below.

### Phase 2: pattern analysis

Find the pattern before fixing.

1. Find working examples. Locate similar working code in the same codebase. Ask what works that is similar to what is broken.
2. Compare against references. When implementing a pattern, read the reference implementation completely. Do not skim. Read every line and understand the pattern fully before applying it.
3. Identify differences. List what is different between working and broken, every difference however small, and do not assume something cannot matter.
4. Understand dependencies. Ask what other components this needs, what settings, config, and environment it needs, and what assumptions it makes.

### Phase 3: hypothesis and testing

Use the scientific method.

1. Form a single hypothesis. State clearly "I think X is the root cause because Y", write it down, and be specific rather than vague.
2. Test minimally. Make the smallest possible change to test the hypothesis, one variable at a time, and do not fix multiple things at once.
3. Verify before continuing. When it worked, move to Phase 4. When it did not work, form a new hypothesis and do not add more fixes on top.
4. When you do not know, say "I do not understand X". Do not pretend to know. Ask for help and research more.

### Phase 4: implementation

Fix the root cause, not the symptom.

1. Create a failing test case. Use the simplest possible reproduction, an automated test when possible, or a one-off test script when there is no framework. You must have one before fixing. Use [test-driven-development.md](test-driven-development.md) for writing proper failing tests.
2. Implement a single fix. Address the root cause identified, with one change at a time, no "while I am here" improvements, and no bundled refactoring.
3. Verify the fix. Check that the test passes now, that no other tests broke, and that the issue is actually resolved. Apply verification before completion from the main skill file before claiming success.
4. When the fix does not work, stop and count how many fixes you tried. When fewer than 3, return to Phase 1 and re-analyze with the new information. When 3 or more, stop and question the architecture as described next. Do not attempt a fourth fix without an architectural discussion.
5. When 3 or more fixes failed, question the architecture. The pattern indicating an architectural problem is that each fix reveals new shared state, coupling, or a problem in a different place, fixes require massive refactoring to implement, or each fix creates new symptoms elsewhere. Stop and question the fundamentals: is this pattern fundamentally sound, are you sticking with it through sheer inertia, and should you refactor the architecture versus continuing to fix symptoms? Discuss with the user before attempting more fixes. This is not a failed hypothesis. This is a wrong architecture.

## Red flags: stop and follow the process

When you catch yourself thinking "quick fix for now, investigate later", "just try changing X and see if it works", "add multiple changes, run tests", "skip the test, I will manually verify", "it is probably X, let me fix that", "I do not fully understand but this might work", "pattern says X but I will adapt it differently", or listing fixes without investigation, stop and return to Phase 1. Proposing solutions before tracing data flow, thinking "one more fix attempt" when you already tried 2 or more, and each fix revealing a new problem in a different place all mean the same thing. When 3 or more fixes failed, question the architecture.

Watch for redirections from the user that signal you are doing it wrong: "Is that not happening?" means you assumed without verifying, "Will it show us...?" means you should have added evidence gathering, "Stop guessing" means you are proposing fixes without understanding, "Ultra-think this" means you should question fundamentals rather than symptoms, and frustrated "We are stuck?" means your approach is not working. When you see these, stop and return to Phase 1.

## Common rationalizations

- "Issue is simple, do not need process" is wrong, because simple issues have root causes too and the process is fast for simple bugs.
- "Emergency, no time for process" is wrong, because systematic debugging is faster than guess-and-check thrashing.
- "Just try this first, then investigate" is wrong, because the first fix sets the pattern. Do it right from the start.
- "I will write the test after confirming the fix works" is wrong, because untested fixes do not stick. Test first proves it.
- "Multiple fixes at once saves time" is wrong, because you cannot isolate what worked, and it causes new bugs.
- "Reference too long, I will adapt the pattern" is wrong, because partial understanding guarantees bugs. Read it completely.
- "I see the problem, let me fix it" is wrong, because seeing symptoms is not understanding the root cause.
- "One more fix attempt" after 2 or more failures is wrong, because 3 or more failures means an architectural problem. Question the pattern instead of fixing again.

## When the process reveals no root cause

When systematic investigation reveals the issue is truly environmental, timing-dependent, or external, you have completed the process. Document what you investigated, implement appropriate handling such as a retry, a timeout, or an error message, and add monitoring or logging for future investigation. But 95 percent of "no root cause" cases are incomplete investigation.

## Root-cause tracing

Bugs often manifest deep in the call stack, such as a command running in the wrong directory, a file created in the wrong location, or a database opened with the wrong path. Your instinct is to fix where the error appears, but that treats a symptom. Trace backward through the call chain until you find the original trigger, then fix at the source.

Use this when the error happens deep in execution rather than at the entry point, when the stack trace shows a long call chain, when it is unclear where invalid data originated, or when you need to find which test or code triggers the problem.

The tracing process runs like this. Observe the symptom, such as a command failing in the wrong directory. Find the immediate cause, meaning what code directly causes it. Ask what called this, and keep tracing up through each caller. At each level ask what value was passed. Find the original trigger, meaning where the bad value came from. In one real example, an empty string passed as a working directory resolved to the current directory, and the empty string came from a test setup value read before its initialization step ran. The fix was to make that value throw when accessed too early, plus validation at each layer.

When you cannot trace manually, add instrumentation. Before the problematic operation, log the arguments, the working directory, the relevant environment, and a stack trace. In tests, log to standard error rather than through a logger that may be suppressed. Run, capture the output, and analyze the stack traces for test file names, triggering line numbers, and patterns.

Finding which test causes pollution: when something appears during tests but you do not know which test, run the tests one file at a time in a loop, checking after each run whether the unwanted file or state appeared, and stop at the first polluter. Adapt the loop to the project's test runner rather than assuming one.

Never fix just where the error appears. Trace back to find the original trigger.

## Defense in depth

When you fix a bug caused by invalid data, adding validation at one place feels sufficient. But that single check can be bypassed by different code paths, refactoring, or mocks. Validate at every layer the data passes through and make the bug structurally impossible.

The four layers are entry point validation, which rejects obviously invalid input at the API boundary, business logic validation, which ensures data makes sense for the operation, environment guards, which prevent dangerous operations in specific contexts such as refusing a destructive command outside temp directories during tests, and debug instrumentation, which captures context for forensics.

When you find a bug, trace the data flow to see where the bad value originates and where it is used, map all checkpoints by listing every point the data passes through, add validation at each layer, and test each layer by trying to bypass one layer and verifying the next catches it. Do not stop at one validation point. Add checks at every layer.

## Condition-based waiting

Flaky tests often guess at timing with arbitrary delays, which creates race conditions where tests pass on fast machines but fail under load or in CI. Wait for the actual condition you care about, not a guess about how long it takes.

Use this when tests have arbitrary delays, when tests are flaky, when tests time out when run in parallel, or when waiting for async operations to complete. Do not use it when testing actual timing behavior such as debounce or throttle intervals, and always document why when an arbitrary timeout is used.

Replace a fixed sleep followed by an assertion with a wait for the condition itself, such as waiting until the result exists, an event appears, a state machine reaches a state, a count reaches a threshold, a file exists, or a compound condition holds. Implement a generic polling helper that calls the condition fresh on every iteration, polls about every 10ms, and always includes a timeout with a clear error naming the condition and the timeout. Polling every 1ms wastes CPU, a missing timeout loops forever, and caching state before the loop reads stale data.

An arbitrary timeout is correct only when it follows a condition wait, is based on known timing rather than guessing, and carries a comment explaining why. For example, wait for the start event first, then wait a documented 200ms because the tool ticks every 100ms and you need two ticks to verify partial output.
