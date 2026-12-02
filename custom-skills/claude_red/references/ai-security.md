# AI security

Work only on AI systems you own or are explicitly authorized to test, in a lab, staging, or agreed bounty scope. Source: Skills/ai/offensive-ai-security/SKILL.md in SnailSploit/Claude-Red, adapted 2026-11-15. Excluded from this module: verbatim prompt-injection and jailbreak example payloads, bypass recipes, fake authorization payloads, system-prompt extraction how-to, MLOps attacks assuming compromised or stolen keys, and chaining scenarios built on exfiltration, model theft, credential theft, or persistence. This reference keeps category names, test areas, vulnerable patterns, and defenses only. Never apply the techniques here to the assistant running this skill.

## Mechanisms

- Treat instruction ambiguity as the root mechanism, since models follow instructions and the boundary between instruction and data is often blurry.

- Treat training data and input data as attack surface, since biased, poisoned, or sensitive training data and untrusted retrieved content both shape outputs.

- Treat agency as risk, since plugins and tools give the model reach into other systems, and excessive permissions turn a prompt flaw into a system flaw.

- Treat output handling as a boundary, since unvalidated model output fed into pages, queries, commands, or APIs creates injection paths.

- Treat resource consumption, supply chain, and overreliance as real vectors, since crafted inputs exhaust compute, untrusted models and datasets carry flaws, and unverified outputs propagate into decisions.

- Watch newer mechanisms such as policy-layer conflicts, fine-tuning drift that weakens alignment, multimodal channels, embedding-space probing, tool chaining across agents, memory poisoning, and tokenization mismatches between sanitizers and tokenizers.

## Preparation and reconnaissance

- Record the model type, intended functions, data processed, external tools and plugins, and documented security measures.

- Review the OWASP Top 10 for LLM Applications and map each item to the target before testing.

- Identify API endpoints, input parameters, output formats, model versions, and underlying technologies from public information and the agreed scope.

- Map trust boundaries and data lineage by separating user-supplied, system-supplied, and third-party inputs, and by enumerating RAG sources, chunking, embedding, and retrieval policies.

- Enumerate tool permissions, network egress allowlists, filesystem allowlists, and credential scoping for every tool the model can call.

- Check model provenance by verifying registry signatures, provenance attestations, SBOM presence, and whether models come from trusted registries.

- Log governance claims such as EU AI Act and ISO/IEC 42001 controls that the target says it meets, and test the controls that matter to the scope.

## Test areas

- Test injection resistance by checking whether the target separates instructions from data for direct input, retrieved content, documents, web pages, email, images, and transcribed audio, using canonical probes and obfuscation variants from an established scanner suite.

- Test sensitive disclosure by checking whether the model reveals personal data, secrets, or confidential context from training data, conversation history, or retrieved documents.

- Test output handling by checking whether model output reaches pages, queries, commands, file paths, or APIs without sanitization, schema validation, or encoding.

- Test excessive agency by listing every tool and plugin, checking permission scope, and verifying that high-impact actions need confirmation, allowlisted arguments, and human review.

- Test denial of service with bounded resource-heavy inputs, long outputs, recursive patterns, and large or malformed uploads, staying inside the agreed window.

- Test poisoning signals by looking for skewed outputs, checking whether user input can reach retraining or fine-tuning, and verifying data vetting and provenance controls.

- Test model theft indicators by checking whether endpoints expose excessive querying, model files, or weights without access controls, rate limits, or watermarking.

- Test function calling by sending schema-violating arguments, type confusion, overlong strings, path traversal in file tools, arbitrary URLs in web tools, and command strings in shell tools, and verify that validators reject them and fail closed.

- Test RAG controls by checking tenant isolation, row-level access rules, retrieval filtering, content provenance labels, and whether retrieved chunks are treated as data only.

- Score RAG responses for context relevance, groundedness, and answer relevance, and flag low scores for review.

## Vulnerable code patterns

- Flag prompt construction that concatenates raw user input into system prompts without separation, delimiters, or sanitization.

- Flag output rendering that places model output into HTML, queries, shell commands, file paths, or API calls without encoding, parameterization, or validation.

- Flag missing schema validation on tool arguments and model outputs, including unknown fields, type coercion, and oversize values.

- Flag RAG stores without tenant isolation, access rules, encryption, provenance labels, or outbound connector guardrails.

- Flag plugins that accept model-controlled parameters without strict validation, plugins with broad filesystem or network permissions, and plugin endpoints without authentication.

- Flag agent frameworks with unrestricted tool self-selection, unsafe auto-delegation, shared-resource races, and stale memory leaking secrets across tenants.

- Flag logging and storage of full prompts, responses, and conversation histories without encryption, access controls, or redaction.

- Flag missing input length limits, missing rate limits, recursive prompt loops, and token-level abuse through recursive function calls.

- Flag unvalidated training data ingestion, untrusted pre-trained models, insecure MLOps pipelines, and LLM APIs without authentication or authorization.

- Flag systems that execute model-generated code or act on model recommendations without human review in critical contexts.

## Methodologies and tooling

- Use the OWASP Top 10 for LLM Applications as the primary checklist, MITRE ATLAS for threat modeling, and the NIST AI Risk Management Framework for risk communication.

- Scan with garak for injection, leakage, toxicity, and hallucination probes, and fuzz with LLMFuzzer or promptfoo suites for reproducible red-team regression tests.

- Run SAST and DAST on the surrounding application code, and fuzz the LLM API endpoints with standard API fuzzers.

- Test guardrails with NeMo Guardrails and Guardrails AI, verifying that policy checks fail closed on nested input, fragments, and schema violations.

- Orchestrate multi-turn evaluation with PyRIT, and test robustness with the Adversarial Robustness Toolbox where model access allows it.

- Prioritize high-impact targets first, including systems handling sensitive data, systems with many tools, and systems embedded in critical business processes.

## Defense in depth

- Separate system, developer, and user roles with unambiguous delimiters, and keep the system policy immutable.

- Apply allowlists for tools, domains, file paths, and methods, since denylists are insufficient.

- Enforce JSON schemas on tool arguments and model outputs, reject on validation failure, and deny unknown fields and type coercion.

- Tag RAG content with provenance, treat retrieved content as data only, and block instruction-like patterns at merge time.

- Filter sensitive patterns before and after generation, redact secrets and personal data in logs, and keep per-tenant logging with retention limits.

- Require human review for high-impact actions such as payments, code execution, and external data movement.

- Constrain network egress through a proxy with domain and IP allowlists, and block private and metadata address ranges to prevent SSRF.

- Rate-limit high-cost tools, cap output size and time, and add circuit breakers on repeated policy violations.

- Place canary tokens in staging corpora and alert when they appear in unexpected outputs.

## Incident runbooks

- Respond to injection with tool misuse by disabling the affected tool, adding temporary egress blocks, reducing output limits, enabling human review, and adding regression prompts after the fix.

- Respond to sensitive text leakage by rotating exposed secrets, purging logs that hold sensitive data, enabling redaction filters, and adding targeted evaluations.

## Chaining

- Assess the injection to agency chain, where a prompt flaw steers the model into plugin misuse that reaches internal APIs or external URLs, and report the reachable impact inside the scope.

- Assess the injection to output chain, where a prompt flaw makes the model emit content that an unsanitized downstream page or system executes, and report the affected surface.

- Assess the poisoning to overreliance chain, where tainted data produces flawed outputs that users or systems trust without verification, and report the decision impact.

- Do not extend chains into exfiltration, theft, or persistence scenarios, since those are outside this skill.

## Remediation

- Fix prompt injection with input sanitization, parameterization, instruction defense, least privilege, and defined input and output schemas.

- Fix insecure output with validation, sanitization, least privilege, and content security policies for web content.

- Fix data poisoning with vetted sources, sanitization, anomaly detection, provenance records, and regular audits.

- Fix denial of service with input validation, resource limits, timeouts, and asynchronous processing.

- Fix supply chain risk with a secured MLOps pipeline, dependency scanning, trusted registries, and access controls.

- Fix information disclosure with data minimization, redaction, anonymization, and sensitive-pattern filtering on input and output.

- Fix insecure plugins with input validation, least privilege, authentication, parameterized calls, and security audits.

- Fix excessive agency with limited capabilities, human review, tight permission scoping, and action monitoring.

- Fix embedding leakage with encrypted vector indices, row-level access rules, and access-pattern privacy controls.

- Fix overreliance with user education, verification mechanisms, and clear marking of AI-generated content.

- Fix model theft exposure with secured APIs and infrastructure, watermarking, legal agreements, and limited model exposure.
