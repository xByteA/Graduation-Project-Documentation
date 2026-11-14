# Changelog

All notable updates to the NephroEdge Architecture & Documentation Hub (`Graduation-Project-Documentation`) are documented in this file.

## [0.2.1.0] - 2026-11-15

### Added
- Repeatable 60-second multi-repository quick-start matrix (`Backend`, `Desktop`, `Mobile`, and `Landing & SaaS Portal`) in `README.md`.
- Clickable repository links across `README.md` for `AhmedNasser-bug/Graduation-Project-Desktop`, `AhmedNasser-bug/Graduation-Project-Mobile`, and `AhmedNasser-bug/Grad_project_landing` (plus clarification regarding unrelated external domain `nephroguard.vercel.app`).

### Changed
- Updated `README.md` repository structure comments (`ADRs 001–008`, `system-architecture.md`, `dependency-graph.md`) and ecosystem visibility table.
- Updated `TODOS.md` repo-transfer note to reflect public hosting of `Graduation-Project-Desktop`, `Graduation-Project-Mobile`, and `Grad_project_landing` under `AhmedNasser-bug`.

## [0.2.0.0] - 2026-11-13

### Added
- Documented `ADR-007` (Avalonia UI `.NET 9` desktop stack decision, single-process Scoped DI + embedded `:5050` hybrid mobile sync topology, and service audit ledger) in `architecture/BACKEND_DESIGN_LOG.md`.
- Documented `ADR-008` reconciling Part 1 backend debt closure (`Services_Unit/Analytics`, `OrderHandshakes`, `LocalSyncHttpHost`, `1-File-1-Class` refactors) and Part 2 Desktop progressive-disclosure UX and SQLite cache auto-heal in `architecture/BACKEND_DESIGN_LOG.md`.

### Changed
- Updated `architecture/system-architecture.md` and `architecture/dependency-graph.md` with accurate `.NET 9` module boundaries, Scoped DI composition, `:5050` loopback/LAN bridge flow, and desktop layer dependencies.
- Marked `1.3 Desktop Direct In-Process C# Binding (M6-DESKTOP-DIRECT)` as `DONE (NephroEdge.Desktop)` in `milestones-and-backlog/OUT_OF_SCOPE_BACKLOG.md` while keeping legacy web prototypes and mobile `:5050` wiring transparently separated.
