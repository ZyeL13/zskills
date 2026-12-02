# Web and API Vulnerability Classes

Checklist of vulnerability classes, summarized in original wording from the bountyforge method. Each class entry states what to check, what counts as proof, and what commonly turns out to be a false positive. This file carries no payload catalog. Craft each test from the target's own behavior, keep tests minimal, and prove impact before claiming severity.

## Identity and authorization

- Check insecure direct object references by requesting another user's object with your own test session, and prove the finding by showing the other user's data in the response rather than by showing a success status alone.

- Check broken access control by replaying an admin or privileged action with a low-privilege test session, and check sibling endpoints and sibling HTTP methods for the same missing check.

- Check authentication bypass by testing login, password reset, session handling, and token validation flows for missing checks, and prove account takeover only by reaching another test account you control.

- Check OAuth and OpenID Connect flows for missing state, missing PKCE, redirect validation gaps, and token leakage, and prove impact by completing a takeover of a test account rather than by describing the flow.

- Check SAML and single sign-on flows for signature validation gaps and assertion confusion, using test identity provider data only.

- Check multi-factor flows for missing verification on sensitive actions, step skipping, and brute-forceable codes, keeping attempt counts low and within program limits.

- Treat an admin-only action that behaves as designed as a centralization observation rather than a finding, unless a lower-privilege actor can reach it.

## Injection

- Check SQL injection by observing error behavior and response differences with minimal probes, and prove it by reading data from a real table rather than by triggering an error message alone.

- Check cross-site scripting in stored, reflected, and DOM forms, prioritizing stored flaws that reach other users, and prove impact by showing script execution in a test victim context rather than by showing reflection alone.

- Check server-side template injection by testing whether template expressions evaluate, and prove impact by showing evaluation output rather than by assuming code execution follows.

- Check server-side request forgery at URL, fetch, import, webhook, and document generation parameters, and prove it by reaching an internal endpoint that returns data rather than by triggering a DNS lookup alone.

- Check XML external entity flaws where XML input is parsed, and prove impact by showing file or internal resource content rather than by showing a parse error.

- Check insecure deserialization where serialized objects cross a trust boundary, and prove impact by showing a state change or code path you control rather than by naming the library.

- Check command, header, and host header injection only where the target passes input into those sinks, and prove each one with an observed effect rather than with a reflected value.

## Cross-site and browser issues

- Check cross-site request forgery on state-changing actions that lack token or origin validation, and prove it with a cross-origin request from a test page you control.

- Check clickjacking only when a sensitive action can be framed and triggered without meaningful user awareness, and include a working demonstration rather than a missing header alone.

- Check open redirects by testing redirect parameters, and raise severity only when the redirect chains into a token flow or a trusted-domain abuse.

- Check cache poisoning and web cache deception by testing whether poisoned responses are served to other users, and prove it with a cached response observed from a second session.

- Check WebSocket endpoints for missing authentication, missing origin checks, and authorization gaps on messages, using the same trigger and impact standard as HTTP endpoints.

## Business logic and state

- Check state machine abuse by skipping workflow steps, replaying completed steps, and submitting actions out of order, and prove impact with a resulting state the design forbids.

- Check limits and caps by testing negative, zero, and boundary quantities, repeated redemptions, and limit resets, and prove impact with an observed bypass of a real limit.

- Check payment and deposit logic for price, quantity, currency, and discount manipulation, using test amounts only and stopping at the proof of a wrong total.

- Check reward and incentive logic for double claiming, referral abuse, and race-driven duplicate grants, and prove impact with a duplicate grant to a test account.

- Check cross-feature abuse where one feature's output feeds another feature's trust assumption, such as a profile field that becomes a privilege or a discount that becomes a payment.

- Check race conditions and time-of-check to time-of-use gaps with parallel requests against test accounts only, and prove impact with a duplicated effect rather than with parallel requests alone.

## API specific issues

- Check GraphQL endpoints for introspection, per-object authorization gaps through generic node lookups, batching abuse, and query depth or cost abuse, proving each with observed data access.

- Check API mass assignment by adding fields the client should not set, such as role or price fields, and prove impact with a persisted change.

- Check API versioning and parameter pollution by testing old versions and duplicated parameters, and prove impact with a behavior change that crosses an authorization boundary.

- Check rate limiting and resource exhaustion claims by measuring whether the bypass scales, and reject a rate limit claim that works once but cannot be repeated at meaningful volume.

## Infrastructure and configuration

- Check subdomain takeover by verifying the DNS record and the provider state, and treat an unclaimable or already-claimed record as a lead rather than a finding.

- Check cloud and infrastructure misconfiguration for open storage, open databases, exposed dashboards, and exposed metadata endpoints, within scope and with minimal requests.

- Check HTTP request smuggling only on targets whose scope permits it, using time-based detection with minimal requests and stopping at the first reliable signal.

- Check information disclosure by reading error pages, debug output, and verbose responses for internal paths, credentials, or user data, redacting anything sensitive in your notes.

- Check LLM and AI features for prompt injection through retrieved content, excessive tool permissions, and unvalidated tool output, proving impact with an action the assistant performed rather than with a surprising reply alone.

## Proving impact for every class

- Show the exact request, the exact response, and the exact harm, with the victim identified as a test account or a clearly described ordinary user who took no unusual action.

- Reject reflection without execution, status codes without data, DNS pings without internal access, and error messages without data access as insufficient proof.

- Chain a weak primitive only when you have demonstrated each link, and recompute severity from the chained demonstration.
