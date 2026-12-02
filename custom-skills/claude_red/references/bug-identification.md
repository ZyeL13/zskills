# Bug identification

Work only on authorized targets, local labs, or CTFs. Source: Skills/fuzzing/offensive-bug-identification/SKILL.md in SnailSploit/Claude-Red, adapted 2026-11-15. Excluded from this module: exploit weaponization and packaging, EDR driver research and evasion pointers, a firmware implant mention, and an exfiltration phrase. Cross-references to out-of-scope repo modules were removed.

## Research workflow

- Run reconnaissance first by recording the target version, dependencies, configuration, and prior art from CVE records, bug trackers, and advisories.

- Map the attack surface by listing every input vector, API, protocol, file format, and privilege boundary before you choose a technique.

- Run static analysis on source when you have it, and focus on parsing, validation, and authentication code first.

- Run dynamic analysis by watching syscalls, network traffic, and file I/O while you feed controlled input, and trace execution paths with a debugger.

- Run fuzzing with a valid seed corpus, a focused harness, and coverage monitoring, then triage crashes by class and exploitability.

- Confirm impact with a minimal proof of concept in the lab that demonstrates the primitive, and stop there.

## Attack surface checklist

- Cover Windows user mode surfaces such as shared memory, RPC, named pipes, file and network I/O, and window messages.

- Cover kernel surfaces such as driver IOCTL handlers, open and close handlers, and modern Linux interfaces including io_uring, userfaultfd, and seccomp user-notifier paths.

- Cover driver entry points by checking which callbacks a driver registers, which IOCTL codes it accepts, and whether user-controlled addresses or sizes reach mapping or copy routines unchecked.

- Cover eBPF and XDP surfaces such as BPF helpers, verifier behavior, JIT output, and the bpf syscall entry path.

- Cover container and micro-VM surfaces such as namespace and cgroup boundaries, device-mapper paths, snapshot backends, and hypercalls in Firecracker, CloudHypervisor, and Kata Containers.

- Cover cloud-native surfaces such as IAM policy misconfiguration, privilege-escalating API actions, SSRF paths into metadata services, control-plane races, and serverless event injection.

- Cover protocol parsers such as QUIC and HTTP/3 frame handling, HTTP/2 stream state machines, gRPC and protobuf length handling, and GraphQL coercion and recursion limits.

- Cover WebAssembly runtimes by validating table element types, import signatures, host-call marshalling, and mixed 32-bit and 64-bit memory handling.

- Cover browser engines by learning the JIT pipeline of the target, including interpreter, mid-tier JIT, and optimizing JIT tiers, plus sandbox and IPC boundaries.

- Cover firmware and embedded surfaces such as UEFI DXE drivers, BMC consoles, ECU and CAN messaging, and BLE and Zigbee stacks.

- Cover mobile surfaces such as iOS IOKit user clients, Android vendor hooks and hardened allocators, and cross-platform bridges in Flutter, React Native, and Unity.

- Cover supply chain surfaces such as dependency confusion, typosquatting, lock file manipulation, build-time injection, CI workflow poisoning, and secrets in build logs.

- Cover confidential computing and GPU surfaces such as TDX and SEV-SNP validation paths, Realm Management Monitor handlers, attestation flows, vGPU manager IOCTLs, and shared VRAM info leaks.

- Cover hardware surfaces at the survey level, including side channels, fault injection, and DMA interfaces, and record which ones need physical access.

## Static analysis

- Review code manually by installing the target, enumerating input paths, studying its file formats and protocols, and hunting logic flaws and memory errors.

- Diff patches by comparing a vulnerable build with a patched build, and treat added bounds checks and validation as pointers to the original flaw.

- Reduce diff noise by comparing close versions, diffing the correct binaries, and using symbols when they are available.

- Use binary diffing tools such as BinDiff, Ghidriff, Diaphora, radiff2, or Ghidra version tracking, and start with unmatched functions and low-similarity matches.

- Triage changed functions by asking whether the change adds a check, narrows a size, validates a length, or restricts a privilege, and correlate with the CVE description when one exists.

- Study the 7-Zip symlink case as a pattern by checking that absolute-path detection matches the path semantics of every platform involved, that dangerous-link checks run for files and directories, and that the final path is validated after concatenation.

- Study the EvilESP case as a pattern by checking that protocol header offsets are validated against the actual buffer length before any read or write.

- Diff Apple updates by fetching the two IPSW builds, extracting the target binaries, and diffing with symbols and Objective-C type information.

- Diff Windows updates by fetching the two builds of the target driver, fetching matching symbols, diffing in IDA or Ghidra, sorting by similarity, and validating in a lab VM on each build.

- Diff Linux kernels at source level when sources exist, and at function level for vendor kernels by comparing module trees first and diffing only the changed modules.

- Flag parser invariants in code review, including offset plus length checked against remaining buffer with a widened type, chained entry fields that must make progress, and fixed-size arrays that must never receive unbounded copies.

- Use static tooling such as Semgrep, CodeQL, Weggli, Joern, Ghidra, Binary Ninja, and Cutter, and prefer current tools over sustain-only ones such as Intel Pin and WinAFL.

## Dynamic analysis

- Reverse engineer running targets by identifying ports and interfaces, breaking on receive paths, and following tainted input buffers through the call stack.

- Instrument binaries with DynamoRIO or Frida Stalker for coverage and tracing, and prefer them over sustain-only frameworks.

- Run dynamic taint analysis by defining taint sources at untrusted input, defining sinks at dangerous operations, and tracking propagation through instrumented execution.

- Use symbolic execution to explore paths that concrete fuzzing misses, with tools such as Angr, Triton, Manticore, KLEE, and S2E, and expect state explosion on loops and large library calls.

- Trace with eBPF tooling such as bpftrace and BCC for low-overhead syscall, heap, and scheduler events during pre-fuzz triage.

- Collect baseline coverage with drcov or Intel PT, visualize cold paths reachable from attacker input, and use the result to pick fuzz targets and seeds.

## Fuzzing overview

- Feed the target malformed and mutated input, watch for crashes and hangs, and treat every crash as a candidate finding until triaged.

- Separate the fuzzer, which generates input and collects coverage, from the harness, which feeds input into one callable target function.

- Detect crashes with sanitizers such as AddressSanitizer for overflows, MemorySanitizer for uninitialized reads, ThreadSanitizer for races, and UndefinedBehaviorSanitizer for undefined behavior.

- Deduplicate crashes by stack hash or coverage signature before manual analysis, and minimize each unique crash before reporting it.

- Read [Fuzzing](fuzzing.md) for harness patterns, campaign setup, and crash triage detail.

## AI-assisted triage

- Use local models for crash-log triage when the code or logs are proprietary, and keep sensitive material off cloud APIs.

- Ask for a root-cause hypothesis, an exploitability assessment, and a suggested primitive, then verify every claim manually.

- Use models to clean decompilation output, suggest names for functions and variables, and draft input grammars from protocol documentation.

- Treat model output as a lead, not a finding, because models hallucinate vulnerabilities and miss novel classes outside their training data.

- Chunk large binaries and logs to fit context limits, and keep the original artifacts beside any model summary.

## Tool selection

- Pick Syzkaller and AFL++ for Linux kernel targets, with KASAN, KCOV, and ftrace as supporting oracles.

- Pick AFL++ and ICICLE for Windows kernel targets, with Driver Verifier as a supporting oracle.

- Pick LibFuzzer and Domato for browser targets, with ClusterFuzz for continuous runs.

- Pick AFL++ and Boofuzz for network services, with Peach as an alternative grammar fuzzer.

- Pick Frida, MobSF, and Objection for mobile targets, with QARK for Android static checks.

- Pick Burp Suite, FFUF, Nuclei, and Semgrep for web targets.

- Pick Binwalk, EMBA, and FACT for firmware targets.

- Pick Trivy, Grype, Syft, and Falco for container targets.

- Migrate old tooling by replacing Intel Pin with DynamoRIO, WinAFL with AFL++ 4.x, Radamsa with LibAFL mutators, and old BinDiff with BinDiff 8 or Ghidriff.
