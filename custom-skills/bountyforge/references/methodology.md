# Methodology

Trust-first iterative hunting, summarized in original wording from the bountyforge method. Every vulnerability is a trust violation of some kind. The system trusted an identity, a piece of state, an input, or an intent that it should have verified. Map the trust first, then hunt the violations.

## The hunt loop

- Map trust endpoints by listing every place the system accepts input, decides authorization, stores state it later believes, or delegates to another service.

- Observe the system with benign requests before forming theories, noting response patterns, error behavior, timing differences, and which inputs actually change behavior.

- Model the system from those observations, marking which endpoints are public or authenticated, which are internal only, how data flows between them, and what each boundary assumes.

- Generate hypotheses from the model by asking what breaks if one specific trust assumption is wrong, and write each hypothesis so it names the endpoint, the assumed trust, and the violation.

- Rank hypotheses by information gain, meaning how much the test teaches you even when it fails, favoring authorization boundaries, serious impact, low test cost, untested surfaces, and chain potential.

- Test minimally with one request and one changed variable, keeping the goal as signal rather than full proof at this stage.

- Interpret the response against the hypothesis as confirmed, contradicted, ambiguous, or blocked, and update the model with what you learned in every case.

- Generate new hypotheses from the updated model, checking sibling endpoints, related parameters, and adjacent trust boundaries for the same weakness.

- Chain confirmed primitives together, looking for read plus write, bypass plus sensitive action, or redirect plus token flow combinations that raise impact.

- Validate impact with the gates in `validation.md`, then kill, escalate, or report the lead with written evidence.

- Loop back whenever a lead stays open, mutating one variable at a time on retest rather than restarting from scratch.

## The five working maps

- Keep an asset map that lists what exists, what you have tested, and what remains untested, so coverage gaps stay visible.

- Keep a trust map that records entities as nodes and trust relationships as edges, noting the kind of trust, how strong it is, and which boundary it crosses.

- Keep an authorization map as an action by actor grid in prose, recording which roles may perform which actions and where you have observed a mismatch.

- Keep a state map that records each important object, its possible states, and the transitions between them, including who may trigger each transition.

- Keep a capability map that records each confirmed primitive as a capability with its impact verb and the boundary it crosses, so chaining stays grounded in proven primitives.

- For contract hunts, keep an invariants file alongside the maps, listing each protocol invariant and the value at risk if it breaks, and feed it from the other five maps.

## Hypothesis quality

- Write hypotheses in the form of an actor doing an action through an endpoint because a named check is missing or wrong.

- Require every hypothesis to name its trust violation, since a hypothesis without a violation is a guess rather than a test.

- Separate the trigger half from the impact half from the start, and never let a proven trigger imply an unproven impact.

- Prefer hypotheses you can test cheaply and safely, and defer hypotheses that need heavy tooling until the cheap tests have shaped the model.

## Time discipline

- Work one bug class at a time and go deep on that class before spraying probes across many classes.

- Switch surfaces when five minutes on one probe produce no signal, and switch context entirely when an hour passes with no progress.

- Ask yourself every twenty minutes whether the current line is still producing signal, and rotate when the honest answer is no.

- Stop a rabbit hole at forty five minutes on a single parameter, record what you tried, and move on.

- Treat a blocked probe as one data point about a defense, try one bypass idea, then rotate rather than fighting the same filter all session.

## Lead handling

- Record every open lead as a research object with its hypothesis, the payload or request tried, the observed response, the chain partners it might combine with, and the next single mutation to try.

- Use exactly three verdicts for a lead, namely finding, open lead, or killed, and never leave a lead in an undefined state at the end of a session.

- Promote a lead to a finding only when both the trigger and the impact are proven with evidence.

- Kill a lead only with written evidence showing why the trigger cannot fire or why the impact does not exist, and keep the kill record so the same lead is not retested blindly.

- Demote a finding back to a lead when validation fails, keeping its evidence and chain partners attached for the next pass.

## Chaining discipline

- Chain only confirmed primitives, and write down each link in the chain with its own evidence before claiming the combined impact.

- Look for chains where a low-severity read enables a write, where a bypass reaches a sensitive action, or where a redirect or token leak feeds an account takeover flow.

- Check that each link in the chain is reachable by the same attacker under the same preconditions, since a chain that needs two different victims is not one attack.

- Recompute severity from the chained impact, not from the sum of the individual severities, and justify the new severity from the combined demonstration.
