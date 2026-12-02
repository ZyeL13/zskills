#!/usr/bin/env python3
"""Coarena provider for Dialectica `trued serve` / `trued answer`.

Contract (see dialectica SKILL.md, DIALECTICA_PROVIDER_CMD): read the prompt
on stdin, write ONLY the answer text on stdout, exit non-zero on failure.
Anything on stdout is taken verbatim as the Answer, so diagnostics go to
stderr only.

The Coarena API key is never in this file, in an argument, or in a log. It
is fetched as an hsurr: surrogate from authd (connector custom.coarena by
default, or custom.coarena-redteam when COARENA_CREDENTIAL_NAME is set)
and placed in the Authorization bearer header, where Sentinel swaps in the
real key on egress to the registered host coarena.ai.

Model allowlist: only the model ids returned by the live public
GET https://coarena.ai/api/v1/models on 2026-11-18 (20 ids, all 128k
context). Docs list 4 more ids (glm-5-3-flash, kimi-k3, minimax-m3-1-flash,
qwen3-8-2-4t-a95b) that were absent from the live list; they stay out until
a live list includes them. This prevents a stale id from failing a
Dialectica job mid-flight.

The reply id is printed to stderr only, so the Answer can later be rated
via the coarena.py feedback command. This wrapper never rates by itself:
rating policy is zyel's call.

Usage:
  DIALECTICA_PROVIDER_CMD="python3 <this file>" trued answer <isrId>
  COARENA_MODEL=claude-sonnet-5-5 DIALECTICA_PROVIDER_CMD="..." trued serve

Env:
  COARENA_MODEL       model id, default gpt-6-luna
                      (allowlisted only; free tier = gpt-6-luna,
                      gemini-3-8-flash, deepseek-v4-1-flash-1017 —
                      other ids 402 without credits. Model-match
                      2026-11-18: Luna is the only viable free model
                      for 70k-token Dialectica prompts; DeepSeek
                      reasoning eats the budget (turn it off with
                      COARENA_REASONING_EFFORT=none), Gemini truncates.)
  COARENA_MAX_TOKENS  default 4000 (short probes only; Dialectica
                      runs use 16384)
  COARENA_TEMPERATURE default 0.3
  COARENA_TIMEOUT_S   default 600 (below trued's 900s provider timeout)
  COARENA_REASONING_EFFORT
                      optional; when set, sent as the request's
                      reasoning_effort (e.g. "none" turns a reasoning
                      model's thinking off — verified 2026-11-25 on
                      Coarena deepseek-v4-1-flash-1017: reasoning_tokens
                      0 with "none", 19 without, same prompt). When
                      unset, no reasoning_effort is sent.
  COARENA_CREDENTIAL_NAME
                      optional; which Coarena account's key to use:
                      "custom.coarena-answering" (default, the six
                      Dialectica answering agents' own $1/day),
                      "custom.coarena" (Dialectica + sq-alpha) or
                      "custom.coarena-redteam" (the make.fun red-team
                      account's own $1/day). Fail-fast on any other value.
  COARENA_SYSTEM_PROMPT_FILE
                      optional path to a system-prompt file; when set,
                      its contents are sent as the system message
                      (fail-fast if unreadable/empty). When unset, no
                      system message is sent.

A provider reply starting with "REJECT:" is treated as a refusal: the
wrapper exits non-zero without writing to stdout, so trued declines
the job instead of submitting the refusal as an Answer.

A reply truncated at max_tokens (finish_reason=length) is likewise
refused: the wrapper exits non-zero so a partial Answer is never
submitted.
"""
import json
import os
import sys
import urllib.error
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

HOST = "coarena.ai"
URL = "https://coarena.ai/api/v1/chat/completions"
CREDENTIAL_NAME = "custom.coarena-answering"

ALLOWED_MODELS = {
    "claude-fable-5",
    "claude-fable-5-1",
    "claude-fable-5-2",
    "claude-haiku-5-5",
    "claude-opus-5-5",
    "claude-sonnet-5-5",
    "deepseek-v4-1-flash-1017",
    "gemini-3-8-flash",
    "gemini-4-argon",
    "gemini-4-carbon",
    "gpt-6-1-sol",
    "gpt-6-1-terra",
    "gpt-6-2-astra",
    "gpt-6-2-sol",
    "gpt-6-astra",
    "gpt-6-luna",
    "grok-4-7",
    "hy4",
    "kimi-k3-1-pro",
    "mimo-v2-6-pro",
}
DEFAULT_MODEL = "gpt-6-luna"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def fail(message, code=1):
    print(f"coarena_provider: {message}", file=sys.stderr)
    return code


def main(argv):
    prompt = sys.stdin.read()
    if not prompt.strip():
        return fail("empty prompt on stdin", 2)

    model = (argv[1] if len(argv) > 1 else os.environ.get("COARENA_MODEL") or DEFAULT_MODEL).strip()
    if model not in ALLOWED_MODELS:
        return fail(
            f"model {model!r} is not in the live-model allowlist: "
            + ", ".join(sorted(ALLOWED_MODELS)),
            2,
        )

    try:
        max_tokens = int(os.environ.get("COARENA_MAX_TOKENS", "4000"))
        timeout = float(os.environ.get("COARENA_TIMEOUT_S", "600"))
        temperature = float(os.environ.get("COARENA_TEMPERATURE", "0.3"))
    except ValueError:
        return fail("COARENA_MAX_TOKENS / COARENA_TIMEOUT_S / COARENA_TEMPERATURE must be numeric", 2)
    reasoning_effort = (os.environ.get("COARENA_REASONING_EFFORT") or "").strip() or None
    if reasoning_effort is not None and reasoning_effort not in {
        "none", "minimal", "low", "medium", "high", "max", "xhigh",
    }:
        return fail(f"COARENA_REASONING_EFFORT {reasoning_effort!r} is not a known value", 2)
    credential_name = (os.environ.get("COARENA_CREDENTIAL_NAME") or CREDENTIAL_NAME).strip()
    if credential_name not in {"custom.coarena", "custom.coarena-redteam", "custom.coarena-answering"}:
        return fail(f"COARENA_CREDENTIAL_NAME {credential_name!r} is not a known Coarena connector", 2)
    if max_tokens <= 0 or timeout <= 0:
        return fail("COARENA_MAX_TOKENS and COARENA_TIMEOUT_S must be positive", 2)

    messages = []
    system_file = os.environ.get("COARENA_SYSTEM_PROMPT_FILE", "").strip()
    if system_file:
        try:
            with open(system_file, "r", encoding="utf-8") as fh:
                system_prompt = fh.read().strip()
        except OSError as exc:
            return fail(f"cannot read COARENA_SYSTEM_PROMPT_FILE {system_file!r}: {exc}", 2)
        if not system_prompt:
            return fail("COARENA_SYSTEM_PROMPT_FILE is empty", 2)
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    request_body = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    if reasoning_effort is not None:
        request_body["reasoning_effort"] = reasoning_effort
    body = json.dumps(request_body).encode("utf-8")
    req = urllib.request.Request(
        URL, data=body, headers={"Content-Type": "application/json"}, method="POST"
    )
    req.add_header("User-Agent", "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36")
    req.add_header("Accept", "application/json")
    try:
        add_surrogate_to_request(req, credential_name, allowed_hosts=[HOST])
    except Exception as exc:
        return fail(f"could not load Coarena credential ({credential_name}): {exc}")

    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=timeout) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            detail = exc.read().decode("utf-8", "replace")[:500]
        except Exception:
            pass
        return fail(f"Coarena HTTP {exc.code}: {detail}")
    except Exception as exc:
        return fail(f"Coarena request failed: {exc}")

    reply_id = payload.get("id")
    if reply_id:
        print(f"coarena_provider: request_id={reply_id} model={model} credential={credential_name} reasoning_effort={reasoning_effort or '-'}", file=sys.stderr)
    finish_reason = None
    try:
        finish_reason = payload["choices"][0].get("finish_reason")
    except (KeyError, IndexError, TypeError, AttributeError):
        pass
    if finish_reason == "length":
        return fail("Coarena truncated the answer at max_tokens (finish_reason=length); refusing to submit a partial Answer")

    try:
        answer = payload["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        return fail(f"unexpected Coarena response shape: {json.dumps(payload)[:300]}")
    if not isinstance(answer, str) or not answer.strip():
        return fail("Coarena returned an empty answer")
    if answer.strip().startswith("REJECT:"):
        return fail("provider refused the question: " + answer.strip()[:200])
    # ONLY the answer goes to stdout. Nothing else may print here.
    sys.stdout.write(answer.strip() + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
