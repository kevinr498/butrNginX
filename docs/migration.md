# Public-baseline migration

butrNginX preserves the already-public sequential implementation from [NginXeo main, commit 3bc6cff1a7ff3dfef6b7c126e4f78ec63278ca04](https://github.com/kevinr498/NginXeo/commit/3bc6cff1a7ff3dfef6b7c126e4f78ec63278ca04), verified Git source tree cff0040b3afc95d65ca11c1d72dd7f95d9daaf72. The new compiler identity is [butr](https://github.com/kevinr498/butr). The predecessor repositories remain separate.

| Antecedent | Successor |
|---|---|
| NginXeo | butrNginX |
| xeo command | butr command |
| main.xeo | main.butr |
| xeo.toml | butr.toml |
| test compiler environment variable XEO | BUTR |
| build/nginxeo | build/butrNginX |

The source operations, literal port, connection limit, explicit manifest permissions and exact response tests of the public predecessor are unchanged by the migration. The HTML/JavaScript assets are rebranded; their bytes and native executable digest need not be the predecessor's original digest. Original Apache License 2.0 text is retained exactly. No private development work is imported into this baseline.

Historical measurements, predecessor compiler commits and original reproduction commands are preserved in [predecessor validation](validation-0.1.0.md), not retranscribed as measurements of the successor. The [roadmap](roadmap.md) distinguishes implemented sequential features from planned event-driven, proxy, TLS and additional production features.

## Renamed baseline validation

The test compiler is butr 0.89.0 (experimental Linux x86-64), rebuilt from the independently tree-verified public Xeo commit `6b20098fa9241775f4e17c90d869fd9d496113f9` (original public tree `058ee97b1c1febccb3de89aa1ce3f8776c418b9c`) with the identity-only migration. The compiler executable SHA-256 was `edfe71c943a3f19fcd6fdf0493f7b7ceb5def8f54e0e2c90f415db59f6b5c290`.

The commands in the README built a 12,728-byte native static Linux x86-64 ELF (SHA-256 `2475d66c715d5809f35bcd87381483dc31fcb815055ae35b3601e05b68aca276`). All 82 native acceptance assertions and 6 build/determinism assertions passed, including 16 exact ordinary HTTP responses from the embedded assets and a clean exit. The generated capability report identifies the fixed 127.0.0.1:18084 listener, 16-connection budget, and no outbound network, runtime filesystem, environment or subprocess capabilities. The report describes fail-closed Linux startup restrictions; this is not independent proof of general platform security. No additional benchmark, event-driven feature or production validation is claimed.
