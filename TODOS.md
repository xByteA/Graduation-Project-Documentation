# TODOS

## Documentation Hub

### Transfer Desktop & Mobile repositories from `AhmedNasser-bug` to `xByteA` when org provisioning opens

**What:** Transfer or mirror `AhmedNasser-bug/Graduation-Project-Desktop` and `AhmedNasser-bug/Graduation-Project-Mobile` into the `xByteA` organization (and deploy `Graduation-Project-AI` once Headstart Phase ML work starts).

**Why:** Unifies repository ownership across all `xByteA` graduation project repositories for team members.

**Context:** Both `https://github.com/AhmedNasser-bug/Graduation-Project-Desktop` and `https://github.com/AhmedNasser-bug/Graduation-Project-Mobile` are currently provisioned as `PUBLIC` repositories under `AhmedNasser-bug` (alongside `https://github.com/AhmedNasser-bug/Grad_project_landing`) because personal tokens lacked `xByteA` org repo-creation rights, and all active URLs are now linked across every `README.md`.

**Effort:** S
**Priority:** P3
**Depends on:** `xByteA` organization admin permission for repo transfer/creation

### Add API Contract Sequence Diagrams for `POST /api/v1/handshakes/{handshakeId}/ack` & `:5050` Conflict Resolution

**What:** Extend `api/API_CONTRACTS_V1.md` and `architecture/API_CONTRACTS_V1.md` with payload schemas and `409 Conflict` sequence flows for closed-loop bedside handshakes.

**Why:** Keeps `Graduation-Project-Mobile` engineers aligned with the `LocalSyncHttpHost` contract implemented in `v0.2.0.0`.

**Context:** `LocalSyncHttpHost` exposes `/api/v1/health`, `/api/v1/shift/active`, `/api/v1/sessions/{sessionId}/telemetry`, `/api/v1/sessions/{sessionId}/incidents`, `/api/v1/handshakes/{handshakeId}/ack`, and `/api/v1/sync/outbox-batch` on port `:5050`.

**Effort:** S
**Priority:** P2
**Depends on:** None

## Completed

### Reconcile ADR-007 & ADR-008 Architecture Logs, Diagrams, and Backlog Status

**What:** Published ADR-007 and ADR-008 in `BACKEND_DESIGN_LOG.md`, updated `system-architecture.md` and `dependency-graph.md`, and marked `M6-DESKTOP-DIRECT` complete for `NephroEdge.Desktop`.

**Why:** Aligns documentation and presentation honesty ledgers with verified backend and desktop codebases as of `v0.2.0.0`.

**Context:** Reviewed against `backend/Tests_Unit` (`11/11` suites) and `desktop/NephroEdge.Desktop.HeadlessTests` (`41/41` iterations).

**Effort:** M
**Priority:** P0
**Depends on:** None
**Completed:** v0.2.0.0 (2026-11-13)
