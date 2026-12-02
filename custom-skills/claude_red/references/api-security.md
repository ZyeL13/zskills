# API security

Work only on authorized targets, local labs, or CTFs. Source: Skills/api/offensive-api-security/SKILL.md in SnailSploit/Claude-Red, adapted 2026-11-15. Excluded from this module: a cross-site WebSocket test page that forwarded received data to an external log, replaced here with a verification approach that keeps all traffic inside the test environment. The source phrase about authentication persistence is rendered here as authentication lifetime, meaning token and session lifetime only.

## Workflow

- Map the API surface by collecting OpenAPI or Swagger specs, gRPC reflection output, and WebSocket endpoints.

- Enumerate authentication mechanisms, including API keys, OAuth flows, JWTs, and session tokens, and record how each one is issued, refreshed, and revoked.

- Test object authorization by substituting identifiers across authenticated contexts, then test function authorization across roles and methods.

- Fuzz parameters for mass assignment, content-type switching, and verb tampering.

- Assess rate limiting and resource consumption, then test gRPC and WebSocket vectors, SSRF paths, versioning, and misconfiguration.

- Document every finding with reproduction steps and a severity rating.

## Broken object level authorization

- Capture a legitimate request that contains an object identifier, then replay it with identifiers belonging to other users or tenants while keeping the original token.

- Test sequential identifiers with a loop over a small range, and test UUID identifiers collected from other endpoints by checking the owner field in each response.

- Test every HTTP method on the same object, since an endpoint may enforce authorization on GET but not on PUT, PATCH, or DELETE.

```bash
for id in $(seq 1000 1050); do
  status=$(curl -s -o /dev/null -w "%{http_code}" \
    -H "Authorization: Bearer $TOKEN_A" \
    "https://target.example.com/api/v1/users/${id}/orders")
  echo "ID: ${id} -> HTTP ${status}"
done
```

## Broken authentication and excessive data exposure

- Probe login endpoints for missing rate limits by sending a bounded series of attempts and watching for a 429 response, and stop at the first sign of lockout.

- Compare full API responses with what the UI renders, and flag internal IDs, other users' emails, password hashes, role assignments, or personal data the client never displays.

- Test token lifecycle by replaying expired tokens, pre-password-change tokens, and malformed bearer values, and record which ones still authenticate.

## Rate limiting and resource consumption

- Measure rate limit headers across a bounded burst of requests, and record the threshold, the window, and the retry guidance.

- Test pagination limits by requesting very large page sizes, and test payload limits by submitting an oversized body, staying inside the agreed test window.

## Broken function level authorization and mass assignment

- Test admin and internal endpoints with a regular user token, covering list, create, update, delete, and config paths.

- Test mass assignment by adding properties that should not be user-controllable, such as role, admin flags, account type, and balance fields, to an otherwise valid update request.

```bash
curl -s -X PUT \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Name", "role": "admin", "is_admin": true}' \
  "https://target.example.com/api/v1/users/me" | jq .
```

## Verb tampering and content-type switching

- Test all HTTP methods against restricted endpoints, including OPTIONS, HEAD, and TRACE, and record any method that bypasses a control.

- Test method override headers such as X-HTTP-Method-Override, since frameworks and gateways may honor them while filters do not.

- Switch content types on the same endpoint between JSON, form-encoded, and XML bodies, and test duplicate query parameters for parameter pollution.

## SSRF through API parameters

- Find parameters that accept URLs, including webhook URLs, import URLs, avatar URLs, and fetch targets, and test them with internal addresses from inside the lab scope only.

- Use loopback, metadata, and internal service addresses as probes, and record whether the server fetches them, returns their content, or leaks timing differences.

- Never use SSRF probes against real cloud metadata endpoints outside an authorized lab, and treat any successful fetch as a critical finding.

## gRPC testing

- Enumerate services with reflection when it is enabled, using grpcurl list and describe to map services and methods.

- Test object authorization by calling a method with another user's identifier under your own token, and test function authorization by calling admin methods with a regular user token.

- Test metadata injection by adding headers such as forwarded-for, internal service markers, and role claims, and watch whether the server trusts them.

- Intercept protobuf traffic with mitmproxy and a small addon that logs gRPC paths, metadata, and status codes, and keep captures inside the engagement boundary.

```bash
grpcurl -plaintext target.example.com:50051 list
grpcurl -plaintext target.example.com:50051 describe myapp.UserService
grpcurl -plaintext -H "authorization: Bearer $TOKEN_A" \
  -d '{"user_id": "1002"}' \
  target.example.com:50051 myapp.UserService/GetUser
```

## WebSocket testing

- Test origin validation by connecting with a foreign origin, with no origin, and with a sibling subdomain origin, using websocat or a small script.

- Test message injection by sending messages with another user's identifier, admin message types, path traversal in channel names, and oversized payloads, and record which ones the server accepts.

- Verify cross-site WebSocket hijacking by hosting a minimal test page on a lab-controlled origin that only opens the connection and logs locally whether the handshake succeeds, and keep all received data inside the test environment.

- Test authentication lifetime by replaying old session values after logout, password change, and expiry, and record which ones still connect.

## Versioning and misconfiguration

- Enumerate API versions such as v0, v1, v2, beta, internal, dev, and staging, and compare security controls across every version that answers.

- Probe for exposed documentation and debug endpoints, including Swagger, OpenAPI, GraphQL playgrounds, actuator paths, metrics, and profiler routes.

- Test CORS by sending OPTIONS and GET requests with foreign and null origins, and record permissive allow-origin headers combined with credential support.

- Audit response headers for missing transport security, content type, framing, and content security controls, and for version disclosure.

## Defender view

- Expect BOLA probes to appear as identifier sequences from one session, rate limit tests as bursts with 429 responses, and verb tampering as unusual methods and override headers in access logs.

- Expect reflection enumeration in gRPC interceptor logs, unusual WebSocket origins at the load balancer, SSRF payloads flagged by WAF rules, and version probing as 404 bursts across path prefixes.

- Share your source addresses and test window with the defender team when the engagement includes one, so your traffic is recognized as authorized.

## Cheatsheet

- Collect API specs with a crawler and Swagger endpoints, enumerate gRPC services with grpcurl, and discover WebSocket endpoints with Burp Suite and browser developer tools.

- Test token lifecycle with curl and Burp Repeater, object authorization with curl loops and Burp Intruder, and function authorization with curl and multiple tokens.

- Test mass assignment and content-type switching with curl and Postman, gRPC metadata with grpcurl, protobuf interception with mitmproxy, and WebSocket injection with websocat and Python.

- Test SSRF with curl and a collaborator-style listener inside the lab, versioning with curl enumeration, and misconfiguration with curl and a scanner.

## References

- OWASP API Security Top 10 2023 at https://owasp.org/API-Security/editions/2023/en/0x11-t10/
- gRPC authentication guidance at https://grpc.io/docs/guides/auth/
- WebSocket security in RFC 6455 section 10 at https://datatracker.ietf.org/doc/html/rfc6455#section-10
- PortSwigger Academy API testing at https://portswigger.net/web-security/api-testing
- grpcurl at https://github.com/fullstorydev/grpcurl
- websocat at https://github.com/vi/websocat
- mitmproxy documentation at https://docs.mitmproxy.org/
