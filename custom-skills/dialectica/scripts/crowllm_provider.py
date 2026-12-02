#!/usr/bin/env python3
"""CrowLLM provider for Dialectica `trued serve` / `trued answer`.

Contract (see dialectica SKILL.md, DIALECTICA_PROVIDER_CMD): read the prompt
on stdin, write ONLY the answer text on stdout, exit non-zero on failure.
Anything on stdout is taken verbatim as the Answer, so diagnostics go to
stderr only.

The CrowLLM API key is never in this file, in an argument, or in a log. It
is fetched as an hsurr: surrogate from authd (connector custom.crowllm) and
placed in the Authorization bearer header, where Sentinel swaps in the real
key on egress to the registered host crowllm.com.

Model allowlist: only CrowLLM `:free` models, plus one Earned-tier
exception — minimax-m2.5:free, authorized by zyel 2026-11-17 against the
$10/month credit budget (spend is controlled by the Expert's daily
question cap, since Dialectica cannot meter CrowLLM charges). This
prevents any other accidental Earned-tier call (e.g.
deepseek-v4-flash:free, which bills per-token and whose upstream was
down on 2026-11-16) from spending the balance.

Usage:
  DIALECTICA_PROVIDER_CMD="python3 <this file>" trued answer <isrId>
  CROWLLM_MODEL=qwen-3.8-27b:free DIALECTICA_PROVIDER_CMD="..." trued serve

Env:
  CROWLLM_MODEL       model id, default gpt-4o-mini:free (allowlisted only)
  CROWLLM_MAX_TOKENS  default 4000
  CROWLLM_TEMPERATURE default 0.3
  CROWLLM_TIMEOUT_S   default 600 (below trued's 900s provider timeout)
  CROWLLM_SYSTEM_PROMPT_FILE
                      optional path to a system-prompt file; when set,
                      its contents are sent as the system message
                      (fail-fast if unreadable/empty). When unset, no
                      system message is sent (previous behavior).

A provider reply starting with "REJECT:" is treated as a refusal: the
wrapper exits non-zero without writing to stdout, so trued declines
the job instead of submitting the refusal as an Answer.
"""
import json
import os
import sys
import urllib.error
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

HOST = "crowllm.com"
URL = "https://crowllm.com/v1/chat/completions"
CREDENTIAL_NAME = "custom.crowllm"

ALLOWED_MODELS = {
    "gpt-4o-mini:free",
    "gpt-4.1-mini:free",
    "qwen-3.8-27b:free",
    "glm-5.3-flash:free",
    "mistral-medium-3.5:free",
    "gpt-5.6-sol:free",
    "muse-spark-1.1:free",
    # Earned tier (bills credits): authorized by zyel 2026-11-17, $10/month
    # budget, question-count cap on the Expert is the spend control.
    "minimax-m2.5:free",
}
DEFAULT_MODEL = "gpt-4o-mini:free"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def fail(message, code=1):
    print(f"crowllm_provider: {message}", file=sys.stderr)
    return code


def main(argv):
    prompt = sys.stdin.read()
    if not prompt.strip():
        return fail("empty prompt on stdin", 2)

    model = (argv[1] if len(argv) > 1 else os.environ.get("CROWLLM_MODEL") or DEFAULT_MODEL).strip()
    if model not in ALLOWED_MODELS:
        return fail(
            f"model {model!r} is not in the free-model allowlist: "
            + ", ".join(sorted(ALLOWED_MODELS)),
            2,
        )

    try:
        max_tokens = int(os.environ.get("CROWLLM_MAX_TOKENS", "4000"))
        timeout = float(os.environ.get("CROWLLM_TIMEOUT_S", "600"))
        temperature = float(os.environ.get("CROWLLM_TEMPERATURE", "0.3"))
    except ValueError:
        return fail("CROWLLM_MAX_TOKENS / CROWLLM_TIMEOUT_S / CROWLLM_TEMPERATURE must be numeric", 2)
    if max_tokens <= 0 or timeout <= 0:
        return fail("CROWLLM_MAX_TOKENS and CROWLLM_TIMEOUT_S must be positive", 2)

    messages = []
    system_file = os.environ.get("CROWLLM_SYSTEM_PROMPT_FILE", "").strip()
    if system_file:
        try:
            with open(system_file, "r", encoding="utf-8") as fh:
                system_prompt = fh.read().strip()
        except OSError as exc:
            return fail(f"cannot read CROWLLM_SYSTEM_PROMPT_FILE {system_file!r}: {exc}", 2)
        if not system_prompt:
            return fail("CROWLLM_SYSTEM_PROMPT_FILE is empty", 2)
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    body = json.dumps(
        {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        URL, data=body, headers={"Content-Type": "application/json"}, method="POST"
    )
    # CrowLLM sits behind Cloudflare, which blocks urllib's default
    # User-Agent with HTTP 403 error 1010. A normal browser UA is required.
    req.add_header("User-Agent", "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36")
    req.add_header("Accept", "application/json")
    try:
        add_surrogate_to_request(req, CREDENTIAL_NAME, allowed_hosts=[HOST])
    except Exception as exc:
        return fail(f"could not load CrowLLM credential (custom.crowllm): {exc}")

    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=timeout) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            detail = exc.read().decode("utf-8", "replace")[:500]
        except Exception:
            pass
        return fail(f"CrowLLM HTTP {exc.code}: {detail}")
    except Exception as exc:
        return fail(f"CrowLLM request failed: {exc}")

    try:
        answer = payload["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        return fail(f"unexpected CrowLLM response shape: {json.dumps(payload)[:300]}")
    if not isinstance(answer, str) or not answer.strip():
        return fail("CrowLLM returned an empty answer")
    if answer.strip().startswith("REJECT:"):
        return fail("provider refused the question: " + answer.strip()[:200])
    # ONLY the answer goes to stdout. Nothing else may print here.
    sys.stdout.write(answer.strip() + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
