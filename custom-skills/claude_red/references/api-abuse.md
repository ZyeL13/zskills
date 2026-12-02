# API abuse

Work only on authorized targets, local labs, or CTFs. Source: Skills/api/offensive-api-abuse/SKILL.md in SnailSploit/Claude-Red, adapted 2026-11-15. Excluded from this module: credential brute-force scripting, bulk data harvesting framed as exfiltration, webhook data interception through an external listener, and account-draining race scripts. The techniques below are rewritten as bounded authorization and logic tests.

## Workflow

- Map the full API surface, including undocumented endpoints, hidden parameters, and debug routes.

- Model each business workflow as a state machine, and mark the steps, transitions, and trust relationships between endpoints.

- Test workflows for skipped steps, state manipulation, and race windows, using small bounded request counts in staging or lab environments.

- Analyze tokens for algorithm, key handling, and claim weaknesses, and test GraphQL batching, depth, and introspection controls.

- Probe pagination, sorting, and filtering for authorization gaps, and test webhook URLs for server-side request forgery against lab-internal targets only.

- Search client code and error responses for leaked keys, and verify authorization consistency across every discovered endpoint.

- Document business impact for each finding with a concrete consequence, not a generic severity label.

## Business logic bypass

- Map the intended transaction flow first, then deviate from it by skipping steps, repeating steps, and reordering steps.

- Test checkout flows by attempting order confirmation without payment, applying a coupon twice, and changing totals between calculation and payment.

- Test price and state manipulation with negative quantities, zero quantities, changed currencies, and direct status transitions such as moving an order back to pending.

- Test each deviation with your own test account and test data, and confirm the server-side state after every attempt.

## GraphQL abuse

- Run an introspection query to extract types, fields, and mutations, and record whether introspection is enabled in production.

- Test query depth with deeply nested selections, and test field duplication with repeated aliases, watching for missing complexity and depth limits.

- Test batching by sending several operations in one request, and check whether rate limits count the HTTP request or each operation inside it.

- Treat batching as a rate-limit and authorization test only, and never use it to run credential guessing or bulk account probing.

## Pagination and enumeration boundaries

- Probe pagination by requesting small, large, negative, and zero page sizes, and record whether the server caps page size and leaks total counts.

- Decode cursor values, forge cursors pointing at arbitrary records, and check whether cursor access respects the same authorization as direct access.

- Test sort and filter parameters for field injection, such as sorting by a sensitive field or filtering by a privileged role, and record any data the response exposes beyond the caller's scope.

- Keep enumeration probes small and bounded, and report an authorization gap as soon as one record outside the caller's scope is returned.

## Webhook SSRF testing

- Register a webhook pointing at a lab-controlled internal endpoint, trigger the test event, and record whether the server issues the callback and what it sends.

- Point webhook URLs at loopback and internal service addresses inside the lab scope to detect server-side request forgery, and record response differences without fetching real internal data.

- List existing webhooks to find internal URLs and stale callbacks, and report any webhook that accepts arbitrary URLs without an allowlist.

## Race conditions

- Identify single-use and balance-sensitive operations such as coupon redemption, transfers, and limited-quantity claims.

- Send a small parallel batch of identical requests, typically 10 to 20, from a test account in staging, and count how many succeed.

- Compare the final server-side state with the expected state, and report a race when one logical operation takes effect more than once.

- Keep race tests small, reversible, and confined to test data, and never run them against production balances or real funds.

## JWT manipulation

- Decode the token and record the algorithm, key identifier, key URL fields, and claims, using jwt_tool or a manual base64 decode.

- Test algorithm confusion by presenting a token signed with a symmetric algorithm where the server expects an asymmetric one, and test none-algorithm variants with different capitalizations.

- Test key identifier injection with path traversal values and unexpected key references, and test key URL fields by pointing them at a lab-hosted key set.

- Test claim tampering only with a known or test secret, by changing role, subject, expiry, and privilege claims, and record which changes the server accepts.

```bash
jwt_tool "$JWT_TOKEN"
jwt_tool "$JWT_TOKEN" -X a
jwt_tool "$JWT_TOKEN" -X n
```

## API key leakage detection

- Search public repositories for the target organization using key and secret patterns, and record repository, path, and exposure date for each hit.

- Extract JavaScript bundle URLs from the target site, scan bundle contents for key and token patterns, and check error responses for leaked values.

- Treat every leaked key as a finding to report immediately, redact the value in your notes, and never use a leaked key beyond confirming exposure within the agreed scope.

- Never retain live secrets in reports, logs, or screenshots, and rotate any test key you exposed during testing.

## Undocumented endpoint discovery

- Discover hidden parameters with Arjun against known endpoints, and mine URL parameters from web archives with ParamSpider.

- Brute-force endpoint names with a small predictable wordlist across version prefixes, and record every path that returns something other than 404.

- Extract API routes from JavaScript bundles by grepping for API path patterns, and verify each discovered route for authorization consistency.

## Resource exhaustion

- Test regular-expression denial of service by measuring response time as input length grows in small steps, and report superlinear growth.

- Test XML handling by sending a small nested-entity document and watching memory and time, and stop at the first sign of disproportionate cost.

- Keep exhaustion tests bounded and reversible, and never run them against production without explicit approval and a stop condition.

## Defender view

- Expect business logic abuse to appear as out-of-order steps, parallel coupon use, and state transitions that violate the application state machine.

- Expect GraphQL abuse as large payloads, deep queries, and introspection from non-development sources, and pagination abuse as abnormal page sizes and high-volume sequential fetches.

- Expect webhook abuse in registration audit logs and outbound connection monitoring, race conditions as bursts of identical requests, and JWT attacks as unexpected header values and external key URLs in auth logs.

- Expect endpoint enumeration as 404 bursts and unusual path patterns flagged by WAF rules.

## Cheatsheet

- Discover hidden parameters with Arjun, mine URL parameters with ParamSpider, inspect GraphQL schemas with curl and GraphQL Voyager, and brute-force endpoints with small wordlist scripts.

- Test workflow bypass and price manipulation with curl sequences, race conditions with Python asyncio or GNU parallel, and JWT handling with jwt_tool and openssl.

- Test pagination boundaries, GraphQL batching limits, and key leakage with curl, Python, gh, and grep, and test webhook SSRF and resource exhaustion with curl and bounded probes.

## References

- OWASP API Security Top 10 2023 at https://owasp.org/API-Security/editions/2023/en/0x11-t10/
- OWASP business logic testing at https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/10-Business_Logic_Testing/
- GraphQL security guidance at https://graphql.org/learn/security/
- PortSwigger race conditions at https://portswigger.net/web-security/race-conditions
- jwt_tool at https://github.com/ticarpi/jwt_tool
- Arjun at https://github.com/s0md3v/Arjun
- ParamSpider at https://github.com/devanshbatham/ParamSpider
- RFC 7519 JSON Web Token at https://datatracker.ietf.org/doc/html/rfc7519
