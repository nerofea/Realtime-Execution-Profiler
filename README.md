# Realtime Execution Profiler

Measure scheduling latency, jitter, IPC overhead, resource contention and deadline misses.

## Hackathon
- Event: [QNX Global Hackathon](https://qnx.devpost.com/)
- Advertised deadline: 2026-12-15 (confirm official timezone and rules).
- Status: preparatory scaffold; no submission functionality implemented.

## Product integration
Oloid / Portable Compute Observability. External product integrations are planned API boundaries, not bundled proprietary source.

## Proposed stack
C++, Rust, QNX SDP 8.0. Versions and sponsor requirements remain to be confirmed.

## Target demonstration
Run a reproducible QNX workload benchmark and report raw samples, percentiles, deadline misses and environment metadata.

## Repository structure
- `docs/`: architecture, roadmap and competition compliance.
- `modules/`: planned domain module boundaries.
- `integrations/`: external adapter contracts and integration notes.
- `tests/`: acceptance test plan.
- `demo/`: demonstration instructions and fixture plan.

No executable application exists yet. See [roadmap](docs/ROADMAP.md) and [competition notes](docs/HACKATHON.md).

## Author
Nerofea — nerofea.official@gmail.com

## License
See the existing LICENSE file if present. Third-party and network-specific terms must be reviewed separately.

## Local development prototype
See [API and CLI usage](docs/API_CLI.md). Initial executable components and local tests are available; competition-specific target integration remains incomplete.
