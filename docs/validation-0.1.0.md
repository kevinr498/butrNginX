# Milestone 0.1.0 predecessor validation

Historical public NginXeo/Xeo validation. The names, commits, executable hashes and reproduction commands below intentionally refer to the predecessor, not renamed butrNginX binaries. See [migration](migration.md) and the current README for successor validation and commands.

Local Linux x86-64 validation on December 25, 2026 UTC using Xeo 0.90.0.

- Native executable: 12,728 bytes (static ELF; stripped).
- SHA-256: b72d4cf70d634aff2f9e4eae52b5bcee6bc789e72615d37a651075cc1c18ea1b
- Acceptance: 16 native HTTP exchanges, 82 assertions (status, content type, length, connection close, bytes, clean exit, ELF signature).
- Build checks: 6 assertions including identical native executable hashes across builds, identical asset reports, rejection of unauthorized port and missing asset.
- One sample median local exchange: 0.302 ms; maximum 4.431 ms (includes startup retry). This is not a statistically adequate throughput/tail-latency benchmark. No performance comparison is claimed.
- Security-report profile: loopback-http-site-sequential, explicit inbound 127.0.0.1:18084; no outbound, filesystem, environment or subprocess grants. Compiler reports mandatory Linux no_new_privs/seccomp policy. This application exercise does not independently audit the compiler sandbox.
- No general proof or production readiness claimed. Native compiler runtime implements this closed serving profile; NginXeo has not yet implemented a general HTTP parser or proxy in source.


## Public compiler reproducibility gate — December 25, 2026 UTC

A separate, clean Linux x86-64 source build reproduced the original
executable byte-for-byte with the **public Xeo 0.89.0** compiler.

- Xeo source commit: `6b20098fa9241775f4e17c90d869fd9d496113f9`
- Verified exact Xeo source tree: `058ee97b1c1febccb3de89aa1ce3f8776c418b9c`
- NginXeo source commit: `604e104bffc7033af1d6d74cf17e70767a147899`
- Verified exact NginXeo source tree: `596caf098b8093017f837964b588e8deff62a6b0`
- Toolchain: Linux x86-64, Rust 1.100.1 (`20ddd0171`), GNU as/ld 2.44.
- Clean locked compiler build: `cargo build --locked -p xeo-cli`
  (default features, unoptimized dev profile with debug info disabled,
  incremental compilation disabled).
- Compiler executable SHA-256 from this particular clean build:
  `f6042d6c23965b56ed9932b6620c0027db8e2377283782690825ea20c5fbb3ec`.
  The compiler's hash need not reproduce across toolchain settings or paths.
- NginXeo executable: **12,728 bytes**, SHA-256
  `b72d4cf70d634aff2f9e4eae52b5bcee6bc789e72615d37a651075cc1c18ea1b`,
  exactly the original binary.
- Acceptance: 16 actual loopback HTTP requests, 82 assertions; all six
  build/determinism/capability checks passed.

Reproduction recipe (from separately obtained public checkouts at the
exact commits above):

```sh
cd /path/to/xeo
git checkout 6b20098fa9241775f4e17c90d869fd9d496113f9
CARGO_INCREMENTAL=0 CARGO_PROFILE_DEV_DEBUG=0 cargo build --locked -p xeo-cli
XEO="$PWD/target/debug/xeo"
cd /path/to/NginXeo
git checkout 604e104bffc7033af1d6d74cf17e70767a147899
mkdir -p build
(cd src && "$XEO" build main.xeo -o ../build/nginxeo)
sha256sum build/nginxeo
python3 tests/acceptance.py
XEO="$XEO" python3 tests/build_checks.py
```

This confirms public reproducibility for the existing restricted sequential
baseline only. It does not establish readiness for public listeners,
event-driven HTTP, proxying, TLS, or production use.
