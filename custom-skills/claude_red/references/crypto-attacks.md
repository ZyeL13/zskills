# Crypto attacks

Work only on authorized targets, local labs, or CTFs. Source: Skills/crypto/offensive-crypto-attacks/SKILL.md in SnailSploit/Claude-Red, adapted 2026-11-15. No excluded categories were found in this module. Full exploit scripts from the source were condensed into identification signals, tool patterns, and remediation, so verify each tool and flag on the test system before use.

## Workflow

- Identify cryptographic touchpoints such as cookies, tokens, API parameters, stored credentials, and signed URLs.

- Fingerprint the algorithm and mode by measuring ciphertext length behavior, detecting block alignment, and checking for Base64 or hex encoding layers.

- Classify the weakness as a padding oracle, ECB determinism, weak MAC construction, RSA parameter flaw, or PRNG predictability issue.

- Confirm the weakness with a bounded test in the lab, document the root cause, and record the remediation path.

## Fingerprinting heuristics

- Treat output whose length is a multiple of 8 bytes as a DES or 3DES candidate, and a multiple of 16 bytes as an AES CBC or ECB candidate.

- Treat output that is plaintext length plus 16 bytes as an AES-GCM candidate with an authentication tag.

- Treat fixed-length output regardless of input length as a hash, not encryption.

## Padding oracle attacks

- Understand the attack as CBC-mode decryption that reveals whether PKCS7 padding is valid, where one bit of feedback per query is enough to decrypt blocks or forge plaintext without the key.

- Identify the oracle by modifying ciphertext and watching for differential responses in status codes, error messages, timing, or application behavior.

- Use padbuster for automated testing against web targets, pointing it at the endpoint, the encrypted value, and the block size, with the error signal that marks invalid padding.

- Write a custom oracle test only when padbuster cannot handle the target encoding or transport, and keep the query volume bounded and inside the agreed window.

- Recommend authenticated encryption such as AES-GCM or ChaCha20-Poly1305, and uniform error handling that never distinguishes padding failures from other decryption failures.

## ECB block manipulation

- Detect ECB mode by encrypting repeated plaintext blocks and checking whether output blocks repeat.

- Test cut-and-paste by rearranging ciphertext blocks of structured ECB-encrypted data and watching whether the server accepts the rearranged plaintext.

- Test byte-at-a-time recovery only against a lab oracle that appends a secret before encrypting, by aligning the unknown byte at a block boundary and comparing output blocks across guesses.

- Recommend replacing ECB with an authenticated mode, and never encrypting structured data block by block with a deterministic mode.

```python
def detect_ecb(ciphertext, block_size=16):
    blocks = [ciphertext[i:i+block_size] for i in range(0, len(ciphertext), block_size)]
    return len(blocks) != len(set(blocks))
```

## Hash length extension

- Understand the attack as a MAC built as a hash of secret plus message with a Merkle-Damgard hash, where an attacker can append data and compute a valid MAC without knowing the secret.

- Confirm the construction by checking the hash family, then use HashPump or hashpumpy with the original MAC, the original data, the appended data, and a range of key lengths.

- Treat HMAC constructions as not vulnerable to length extension, and pivot to other vectors when HMAC is confirmed.

- Recommend HMAC or a modern MAC, and never build authentication as a raw hash of secret plus message.

## RSA attacks

- Start with the public parameters by extracting the modulus and exponent, checking key size, and testing for shared factors across keys.

- Use RsaCtfTool for automated analysis, including Wiener, small-factor, and Fermat attacks, common-factor checks across key pairs, and decryption with a recovered weak key.

- Test small public exponent cases where the plaintext is short enough that no modular reduction occurs, and test broadcast cases where the same message reaches several recipients with a small exponent.

- Test Bleichenbacher oracles by watching for systems that distinguish valid from invalid PKCS#1 v1.5 padding in errors, alerts, or timing, and note that full recovery needs on the order of a million queries.

- Test Coppersmith cases where part of a factor or plaintext is known, using SageMath lattice methods with a bounded unknown portion.

- Recommend at least 2048-bit keys with OAEP padding, and retire PKCS#1 v1.5 for encryption.

## Weak random number generation

- Look for generators seeded from timestamps, process IDs, or low-entropy pools, and for token generation built on non-cryptographic generators.

- Understand MT19937 state recovery as a consequence of observing 624 consecutive 32-bit outputs, reversing the tempering transform, and reconstructing the internal state to predict future outputs.

- Test time-seeded generators by narrowing the seed window around the observed output time and replaying candidate seeds in the lab.

- Recommend cryptographically secure generators such as the secrets module or the operating system random source, and never seed security tokens from time or process state.

## Timing side channels

- Look for byte-by-byte comparison of MACs, tokens, or passwords, where each correct byte adds measurable time.

- Measure response times with many samples per candidate, compare medians or percentiles, and account for network jitter with statistical rigor.

- Recommend constant-time comparison for every secret value, and uniform response handling that does not leak comparison progress.

## AES-GCM nonce reuse

- Understand nonce reuse as catastrophic, since two ciphertexts under the same key and nonce expose the XOR of their plaintexts and allow recovery of the authentication key through the GHASH polynomial relation.

- Detect reuse by collecting ciphertexts and nonces from lab traffic and checking for repeated nonces under one key.

- Recommend unique nonces per key, counter-based nonce management, and misuse-resistant modes such as AES-GCM-SIV or XChaCha20-Poly1305 as defense in depth.

## Key derivation weaknesses

- Identify the key derivation function, the iteration count, the salt, and the hash, and compare them with current OWASP guidance.

- Flag PBKDF2 iteration counts below 1,300,000 for SHA-1, below 600,000 for SHA-256, and below 210,000 for SHA-512.

- Flag single-pass hashing without salt, and recommend Argon2id or PBKDF2 at recommended counts with unique salts.

## Defender view

- Watch for padding oracle probing as hundreds of requests to one endpoint with single-byte ciphertext changes and binary pass or fail responses.

- Watch for ECB probing as long runs of repeated characters sent to encryption endpoints, and for length extension as null bytes and overlong bodies in parameters and cookies.

- Watch for RSA harvesting as repeated public key and certificate requests, for timing attacks as high-concurrency bursts to verification endpoints with stepped latency, and for nonce reuse as counter resets or collisions in encryption operations.

## Cheatsheet

- Start an encrypted cookie test by modifying the last byte and watching for a response difference, then use padbuster for CBC targets.

- Start an encrypted token test by sending repeated blocks and checking for repetition, then test block rearrangement for ECB targets.

- Start a MAC test by confirming a Merkle-Damgard hash, then use HashPump for extension attempts.

- Start an RSA test by extracting the modulus and exponent, then use RsaCtfTool for parameter attacks.

- Start a session token test by collecting many outputs and checking for generator predictability, and start an auth endpoint test by measuring per-byte response time.

- Start a GCM test by checking for nonce reuse across captured messages, and start a password-derived key test by identifying the derivation function and iteration count.

## References

- Vaudenay on CBC padding flaws, EUROCRYPT 2002.
- Bleichenbacher on chosen ciphertext attacks against PKCS#1, CRYPTO 1998.
- Duong and Rizzo on practical padding oracle attacks, USENIX WOOT 2010.
- Coppersmith on small solutions and low exponent RSA, Journal of Cryptology 1997.
- CWE-327 for broken or risky algorithms, CWE-328 for weak hashes, and CWE-330 for insufficient randomness.
- OWASP password storage guidance for PBKDF2 and Argon2id parameters.
- RsaCtfTool at https://github.com/RsaCtfTool/RsaCtfTool
- PadBuster at https://github.com/AonCyberLabs/PadBuster
- HashPump at https://github.com/bwall/HashPump
