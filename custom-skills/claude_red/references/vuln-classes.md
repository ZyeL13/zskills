# Vulnerability classes

Work only on authorized targets, local labs, or CTFs. Source: Skills/fuzzing/offensive-vuln-classes/SKILL.md in SnailSploit/Claude-Red, adapted 2026-11-15. Excluded from this module: a Secure Boot case study framed around persistence, a credential harvesting case study, a vulnerable-driver abuse section, and persistence and rootkit phrasing in impact text. CVE examples below are condensed teaching summaries, so verify each one against its advisory before citing it.

## Memory corruption

### Stack buffer overflow

- Look for unchecked copies into fixed-size stack buffers, especially unsafe string functions fed with user input.

- Study CVE-2024-27130 in QNAP QTS and QuTS hero, where unchecked copies in the web administration interface allowed remote code execution, fixed by bounds-checked copies and input validation.

### Use-after-free

- Look for objects used after release, especially in code with complex lifetimes such as browsers, graphics stacks, and kernel subsystems.

- Study CVE-2024-2883 in Chrome ANGLE, where WebGL contexts destroyed while still referenced left dangling pointers, fixed with reference counting and lifetime management.

### Heap buffer overflow

- Look for writes past dynamically allocated buffers, especially in parsers that trust length fields from untrusted input.

- Study CVE-2023-4863 in libWebP, where malformed Huffman data overflowed a heap buffer during image decoding, fixed by bounds checking in BuildHuffmanTable.

### Out-of-bounds read

- Look for reads past buffer bounds that leak pointers, metadata, or layout information, and treat them as enablers for further exploitation.

- Study CVE-2024-53108 in the Linux AMDGPU display driver, where EDID parsing read past buffer bounds, fixed by length validation.

### Uninitialized memory use

- Look for stack, heap, or pool memory read before initialization, especially variables passed back to userspace.

- Study CVE-2024-26581 in Linux netfilter, where an uninitialized variable in nft_pipapo_walk leaked kernel addresses, fixed by explicit initialization.

### Reference counting bugs

- Look for missing increments, missing decrements, and counter overflows that free objects while references remain.

- Study CVE-2022-32250 in Linux nf_tables, where a stateful expression lifetime error produced a use-after-free, fixed by corrected reference counting.

### NULL pointer dereference

- Look for missing validation of offsets and lengths before pointer use in protocol parsers, and treat kernel cases as availability findings first.

- Study CVE-2023-52434 in the Linux SMB client, where malformed create contexts caused a kernel panic, fixed by offset and length validation.

## Logic flaws and race conditions

### Race conditions

- Look for shared state accessed without synchronization, and test file permission checks, object swaps, and multi-threaded state changes.

- Study CVE-2024-26218 in the Windows kernel, a TOCTOU race between validation and use that allowed privilege escalation, fixed by atomic handling.

### Time-of-check time-of-use

- Look for check-then-use gaps where the checked resource can change before use, including symlink swaps between a safety check and a write.

- Study the 7-Zip symlink traversal cases CVE-2025-11001 and CVE-2025-11002, where crafted symlinks escaped the extraction directory, fixed by stricter symlink validation.

### Double-fetch

- Look for kernel code that reads user memory twice and acts on the second read, and fix by copying once and operating on the stable copy.

- Study CVE-2023-4155 in Linux KVM AMD SEV handling, where a VMGEXIT reason code changed between reads, fixed by single-read handling.

### Authentication and authorization logic flaws

- Look for missing checks, state confusion, parameter tampering, and session flaws that bypass authentication without any memory corruption.

- Study CVE-2024-0012 in Palo Alto PAN-OS, where crafted requests bypassed management interface authentication, fixed by corrected validation logic and restricted management access.

### Arbitrary write

- Look for IOCTL handlers and interfaces that accept function pointers, addresses, or sizes without validation, and treat a controlled write to a controlled address as a top-severity primitive.

- Study CVE-2024-21338 in the Windows AppLocker driver, where an IOCTL handler invoked caller-supplied function pointers, fixed by a previous-mode check.

### Locking and RCU misuse

- Look for missing locks, wrong lock ordering, and RCU violations that free objects while other threads still hold references.

- Study CVE-2023-32629 in Linux nf_tables, where unsynchronized batch handling produced a use-after-free, fixed by locking and reference counting.

## Type confusion, integers, and parsers

### Type confusion

- Look for objects processed as the wrong type, unsafe casts, and JIT optimizations that assume types the runtime does not guarantee.

- Study CVE-2024-7971 in V8 TurboFan, where bounds-check elimination confused tagged pointers with small integers, fixed by corrected type tracking.

- Learn the standard JIT primitive ladder of address leak, fake object, arbitrary read and write, and code execution, and use it only to judge severity in the lab.

### Integer overflow, underflow, and truncation

- Look for size arithmetic that wraps, especially addition and subtraction feeding allocations, loop bounds, and copy lengths.

- Study CVE-2024-38063 in the Windows TCP/IP stack, where an IPv6 integer underflow led to remote code execution, fixed by underflow checks.

- Watch signed-to-unsigned conversions, where a negative signed value becomes a huge unsigned value when cast.

- Study CVE-2024-47606 in GStreamer, where a signed underflow became a huge allocation request that wrapped to a tiny buffer, fixed by negative-value checks and safe arithmetic.

### Parser vulnerabilities

- Treat every parser as a high-value target, because parsers handle untrusted structured input with complex state machines and legacy compatibility paths.

- Check network parsers for frame length overflows, stream state desync, varint errors, and missing recursion or depth limits, using the relevant RFC as the oracle.

- Check file parsers for dimension overflows, chunk handling errors, decompression bombs, path traversal, and symlink attacks.

- Study CVE-2024-27316 in nghttp2, where unlimited CONTINUATION frames exhausted server memory, fixed by a total accumulated header size limit.

- Check media parsers for frame size overflows and codec-specific bugs, since media files are shared widely and processed automatically.

### WebAssembly runtime flaws

- Look for JIT register allocation errors, missing stack maps for garbage collection, WASI host-call escapes, and memory model bugs in newer features.

- Study CVE-2022-31146 in Wasmtime, where a register allocator migration dropped stack maps for live references and caused a use-after-free, fixed by corrected liveness handling.

## Format strings and injection

### Format string flaws

- Look for user-controlled data passed as the format argument to printf family functions, syslog, and similar calls.

- Treat the class as dual-primitive, since format directives can read memory and the write directive can write to attacker-chosen addresses.

- Study CVE-2023-35086 in ASUS router firmware, where user input reached syslog as a format string, fixed by passing a fixed format string and enabling format-security warnings.

### Archive and document parsers

- Look for filename ambiguity, extraction logic flaws, and heap overflows in archive and document handling.

- Study CVE-2023-38831 in WinRAR, where same-name folder and file entries caused execution of a hidden file, fixed by corrected handling and warnings.

- Study CVE-2023-21716 in Microsoft Word RTF parsing, where font table entries overflowed a heap buffer, fixed by bounds checking.

## Drivers, filesystems, and hardening

### IOCTL and syscall handlers

- Look for size confusion, unprobed user pointers, double-fetch, and incomplete pointer chasing in driver control paths.

- Study CVE-2023-21768 in Windows AFD.sys, where buffer size confusion in an IOCTL handler allowed privilege escalation, fixed by strict size validation and pointer probing.

### Driver and peripheral interfaces

- Look for descriptor parsing without bounds checks in USB, HID, audio, and video drivers, and treat emulated devices as attacker-controlled input.

- Study CVE-2024-53150 in Linux ALSA USB audio, where short descriptor length fields caused out-of-bounds reads, fixed by descriptor validation.

- Study CVE-2025-24983 in Win32k, where GUI object lifetime errors caused a use-after-free, fixed by hardened lifetime handling.

### Filesystem and mount flaws

- Look for capability and ownership errors when files move between layers, namespaces, or mounts, especially in container storage.

- Study CVE-2023-0386 in Linux OverlayFS, where setuid handling across layers allowed container escape, fixed by capability validation.

- Study CVE-2022-0847 (Dirty Pipe), where an uninitialized pipe buffer flag allowed overwriting read-only files, fixed by proper flag initialization.

### Kernel hardening and info leaks

- Look for APIs and paths that disclose kernel addresses, and treat pointer leaks as findings that enable further exploitation.

- Study CVE-2025-53136, where Windows kernel information queries leaked addresses that defeated address randomization, fixed by restricting the queries.

## Impact assessment and classification

- Separate impact from exploitability, since a critical bug can be hard to exploit and an easy bug can have limited impact.

- Classify impact as remote code execution, local privilege escalation, information disclosure, or denial of service, and record the evidence for the class you choose.

- Weigh attack complexity, attack vector, privileges required, and user interaction before you assign severity.

- Score with CVSS v3.1 or v4.0, justify every metric in one sentence, and add a business impact note when CVSS understates the real risk.

- Check EPSS scores and CISA KEV listing status for prioritization, and treat KEV-listed items as urgent.

- Consider chaining explicitly, since an info leak plus a write primitive is more severe than either finding alone.

- Follow responsible disclosure by reporting through the vendor channel, allowing reasonable fix time, and coordinating publication.

- Write each finding with a one-sentence summary, impact, affected versions, prerequisites, reproduction steps, proof of concept, suggested fix, and references.

## Practice exercise

- Pick four to six recent CVEs across at least three categories, and write one vulnerability card per CVE with class, impact, versions, root cause, preconditions, and risk rating.

- Pin every proof-of-concept reference to a commit or release tag, verify its authenticity, and test only in an isolated lab with snapshots and no outbound access.

- Design one plausible chain from two or more selected items, and describe the preconditions, boundary crossings, and final impact.
