# butrNginX

A native butr web server and future reverse proxy project, derived from the already-public NginXeo baseline.

**Development milestone 0.1.0 — not production-ready.** The first executable serves three compile-time embedded assets using butr's native std.web implementation. It is a real, static Linux x86-64 ELF, not a wrapper around NGINX or another server. This deliberately limited sequential baseline establishes the path from butr source and explicit capabilities to actual HTTP traffic.

## Build and test

Requires a compatible Linux x86-64 [butr compiler](https://github.com/kevinr498/butr) with the fixed embedded-site profile (web.serveSite). The compiler executable is butr, sources have the .butr extension and the project manifest is butr.toml. No compiler binary is distributed here. Python 3 is needed only for tests, not for serving.

```sh
mkdir -p build
(cd src && butr build main.butr -o ../build/butrNginX)
python3 tests/acceptance.py
BUTR=butr python3 tests/build_checks.py
```

The executable listens only on IPv4 loopback port 18084 and exits after 16 accepted connections (or the profile's failure/timeout conditions). Do not expose it to untrusted networks. It accepts a deliberately narrow HTTP/1.1 GET profile, not arbitrary browsers or HTTP clients.

## Evidence and roadmap

The [historical predecessor validation](docs/validation-0.1.0.md) documents reproducibility of the already-public NginXeo sequential executable with the public Xeo compiler. The renamed butrNginX source keeps that restricted serving profile; its brand, filenames and output identity change, so older executable digests describe the predecessor only. No runtime filesystem or outbound network capability is granted.

See [migration](docs/migration.md) for provenance and [capability matrix and delivery gates](docs/roadmap.md). The next phases require general-purpose bounded byte buffers, socket ownership and event-driven I/O. The current public baseline does not claim an implemented event-driven server, reverse proxy, TLS, general HTTP conformance, production security, or superior performance to NGINX.

Licensed under [Apache License 2.0](LICENSE).
