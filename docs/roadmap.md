# butrNginX architecture and delivery gates

## Design references

- [NGINX beginner's guide](https://nginx.org/en/docs/beginners_guide.html): separate configuration/control from request handling; start validated replacements before draining old workers.
- [NGINX architecture](https://blog.nginx.org/blog/inside-nginx-how-we-designed-for-performance-scale): multiplex many connections per worker; avoid a thread per connection.
- [NGINX upstream module](https://nginx.org/en/docs/http/ngx_http_upstream_module.html): explicit upstream groups and bounded connection reuse.
- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) and [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112.html): semantic and message framing standards for the eventual HTTP/1.1 implementation.
- [butr](https://github.com/kevinr498/butr): compiler and capability model underpinning this project, derived from the separately maintained [Xeo](https://github.com/kevinr498/xeo) public baseline.

These are design references. No NGINX source code has been copied.

## Capability matrix

| Capability | Status | Evidence / gap |
|---|---|---|
| butr native executable | Tested | Linux x86-64 static ELF, real execution |
| Embedded HTML/CSS/JS | Tested | Exact response bytes and content metadata |
| Bounded connection lifetime | Tested, restricted | 16 sequential accepted connections |
| Compiler capability validation | Tested, restricted | Incorrect listener grant rejected |
| Runtime deny-by-default policy | Compiler-provided restricted profile | Compiler security report; not independently audited |
| General typed configuration | Planned | Current literal entry and compiler manifest only |
| HTTP/1.1 conformance | Unsupported | Narrow fixed GET profile only |
| butr-owned socket resources and byte buffers | Planned | General-purpose interfaces required |
| epoll and nonblocking event loop | Planned | Current native implementation sequential |
| ARM64 server execution | Unsupported | Requires native implementation and hardware validation |
| Disk serving, cache, compression, ranges, sendfile | Planned | No filesystem capability today |
| Upstreams, proxy, TLS, pooling | Planned | No outbound capability today |
| Graceful reloads, workers, telemetry | Planned | No long-running worker model today |
| HTTP/2, WebSockets, SSE, gRPC, QUIC | Planned | Not silently negotiated |
| Formal verification | Not established | No checked proofs declared for this executable |
| Cross-server benchmarks | Not performed | Bounded local sample is not comparable |

## Incremental gates

1. **Native foundation:** establish bounded owned byte buffers, scoped connection ownership and event readiness in butr; implement a strict HTTP/1.1 state machine, typed configuration, static serving and comparable local benchmarks. Begin with controlled loopback workloads; expose nothing publicly before independent review.
2. **Reverse proxy:** narrowly scoped upstream destinations, typed request/response representations, safe streaming, bounded pools, health checks, load balancing and explicit retry policies. No unrestricted dynamic outbound access.
3. **Operations:** audited TLS library bindings, secret handles, structured redacted logs, metrics, resource budgets and transactional configuration activation. Drain workers without abandoning accepted traffic.
4. **Protocols:** add independently tested HTTP/2 then WebSockets, SSE, gRPC; HTTP/3 after QUIC dependency and platform review.
5. **Optimization and verification:** profile actual allocations, connection memory, latency and throughput. Publish comparable test configurations, raw measurements, checked proof obligations and limitations.
6. **Release:** protocol interoperability, hardware ARM64 validation, sustained load, independent audit, packaging and operational documentation.

### Architecture rules

Data plane in butr; narrow audited platform primitives belong in the general butr standard library, not ad hoc escape hatches. Establish ownership and capability semantics before expanding syscalls. Use bounded queues and explicit deadlines. Reject unsupported configuration instead of pretending to apply it. Keep the active configuration until the replacement is validated. Never let performance targets override safety or correctness.
