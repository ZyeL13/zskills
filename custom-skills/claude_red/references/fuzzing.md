# Fuzzing

Work only on authorized targets, local labs, or CTFs. Source: Skills/fuzzing/offensive-fuzzing/SKILL.md in SnailSploit/Claude-Red, adapted 2026-11-15. Excluded from this module: the EDR and Windows scanning engine subsection, including scanner-specific harnesses. Generic driver interface fuzzing is covered below without scanner targeting.

## Fuzzer types

- Use black-box fuzzers such as Peach and Boofuzz for fast, low-coverage probing without instrumentation.

- Use grey-box fuzzers such as AFL++, Honggfuzz, libFuzzer, and WinAFL successors for coverage-guided campaigns with good speed.

- Use snapshot fuzzers such as Nyx, wtf, and Snapchange for the fastest execution on stateful targets.

- Use white-box tools such as KLEE, QSYM, and SymSan for the best coverage at the slowest speed.

- Use ensemble setups that combine AFL++, Honggfuzz, and libFuzzer on a shared corpus for the best coverage at good speed.

- Pick directed fuzzing with AFLGo or UAFuzz for specific functions, grammar fuzzing with AFLSmart or Tlspuffin for structured formats, concolic assistance with QSYM or Driller for hard branches, and kernel fuzzing with syzkaller, kAFL, or wtf.

## Workflow

- Research the target by mapping input surfaces such as files, network, IPC, syscalls, and IOCTL, and rank previously patched code, complex parsers, new code, and input ingestion points first.

- Build with instrumentation, using AFL++ compilers for grey-box runs and sanitizer flags for libFuzzer runs, plus a CmpLog build for hard comparisons.

```bash
CC=afl-clang-fast CXX=afl-clang-fast++ cmake -DCMAKE_BUILD_TYPE=Release .. && make -j
```

- Write a harness that feeds one input to one target function, resets state between runs, and uses in-process mode where the fuzzer supports it.

- Build a seed corpus from the target test suite, bug reports, and real samples, then minimize with afl-cmin and trim inputs with afl-tmin.

- Launch parallel fuzzing with one primary and several secondary instances, enable CmpLog on secondaries, and add a dictionary for structured formats.

```bash
afl-fuzz -M f1 -i seeds -o findings -x dict.txt -- ./target @@
afl-fuzz -S s1 -i seeds -o findings -c 0 -- ./target @@
```

- Unstick a stalled campaign by enabling CmpLog, adding a dictionary, switching to directed fuzzing, adding concolic assistance, snapshotting the target, or tuning map size and scheduler settings.

- Triage crashes by minimizing the input, reproducing under a sanitizer with symbolization, hashing coverage, and bucketing by signature before manual analysis.

```bash
afl-tmin -i crash -o crash.min -- ./target @@
ASAN_OPTIONS=abort_on_error=1:symbolize=1 ./target crash.min 2>asan.log
```

## Harness patterns

- Write a libFuzzer harness as a single function that takes a byte buffer and size, calls the target parser, and returns zero.

- Write a Honggfuzz harness with an iteration loop that initializes once, feeds each buffer through an in-memory stream, and resets target state per iteration.

- Write an AFL++ in-process harness with a loop macro that re-reads input and processes it many times per fork.

- Keep harnesses small, deterministic, and free of network and filesystem side effects, and pin random seeds where the target uses them.

## Oracle selection

- Use AddressSanitizer and HWASan for memory safety, MemorySanitizer for uninitialized reads, and ThreadSanitizer for concurrency bugs.

- Use UndefinedBehaviorSanitizer for undefined behavior, TypeSan for type safety, and hardened allocators such as Scudo for heap bugs.

- Use KASAN, KMSAN, and KCSAN for kernel memory and concurrency bugs, KUBSan for kernel undefined behavior, and KCFI for kernel control-flow integrity.

- Use QASAN or DynamoRIO for binary-only targets, and property oracles such as idempotency, differential comparison, and invariant checks for logic bugs.

- Set sanitizer options explicitly, including abort on error, symbolization, stack-use-after-return detection for ASan, and stack traces with halt on error for UBSan.

## Kernel fuzzing with syzkaller

- Configure syzkaller with a target triple, workdir, kernel object path, image, SSH key, process count, and a limited syscall allowlist for the subsystem you study.

- Deepen coverage by limiting enabled syscalls, extracting constants with syz-extract, and enabling KASAN, KCFI, debug info, and kcov filters.

- Inject network input through TUN and TAP devices with pseudo-syscalls, and decode crashes with the kernel stacktrace script.

- Reproduce a crash with syz-execprog against the saved reproducer, and record the kernel build, config, and reproducer together.

## Driver interface fuzzing

- Fuzz driver interfaces by opening the device, sending controlled buffers through the control call, and watching for verifier violations and bug checks.

- Snapshot after initialization and right before the parse or dispatch loop, and monitor for driver verifier and IRQL faults.

- Analyze crashes in WinDbg with symbol fixes, automated analysis, stack traces, and heap inspection.

## Language and platform targets

- Fuzz Rust targets with cargo test, Miri, careful mode, cargo fuzz, Loom for concurrency, and coverage runs, focusing unsafe blocks on raw parts, unchecked indexing, transmute, pointer arithmetic, and FFI truncation.

- Fuzz embedded and binary-only targets with LibAFL, Retrowrite or QASAN for binary rewriting, and Nautilus for grammar-based structured input.

- Fuzz Go with the built-in fuzzer, Python native extensions with Atheris, Rust with cargo-fuzz or honggfuzz-rs, JS engines with Fuzzilli, Wasm runtimes with differential harnesses, and smart contracts with Echidna and Foundry fuzzing.

## Continuous fuzzing

- Run a short smoke fuzz of about 15 minutes in CI, upload any crashes as artifacts, and keep the corpus cached between runs.

- Use ClusterFuzzLite for continuous fuzzing with AFL++, libFuzzer, or Honggfuzz, and file issues automatically from new crashes.

## Crash analysis

- Enable core dumps on Linux, capture the crashing input, and inspect the backtrace, registers, and faulting address with gdb and addr2line.

- Enable local dumps and PageHeap on Windows for heap corruption triage.

- Read kernel sanitizer reports from dmesg, decode stack traces with the kernel script, and record binary hashes and sanitizer options with every crash.

- Prove reproducibility by pinning CPU governor settings where feasible, fixing random seeds, saving input sequences for in-process mode, and re-running the minimized input on the same build.

## Tool index

- Use AFL++ for general grey-box fuzzing with CmpLog, MOpt, and Nyx snapshot mode, and Honggfuzz for Intel PT feedback and in-process mode.

- Use libFuzzer for in-process fuzzing with source, syzkaller for kernel syscall fuzzing, wtf for Windows snapshot fuzzing, and Nyx and Snapchange for snapshot fuzzing.

- Use LibAFL for custom Rust fuzzing frameworks, AFLGo for directed fuzzing, kAFL for kernel and OS fuzzing, and Jackalope for binary coverage-guided fuzzing.

- Use cargo-fuzz for Rust, Atheris for Python, Nautilus for grammar-based fuzzing, AFLTriage for automated triage, afl-cov for coverage analysis, and ClusterFuzz for distributed infrastructure.
