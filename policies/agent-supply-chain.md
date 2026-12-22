# Proposed SOP — trusted agent skills and supply-chain review

## Purpose and scope

INFERRED — Establish a shared trust process for Hermes, Codex, Claude Code and other compatible agents. Cover external skills, plugins, MCP servers, agent instruction bundles and their executable dependencies. This is a draft for owner review, not an installed control or authorization to change production systems.

## Phase 0A — inventory and exposure assessment

- Inventory installed skills, agent profiles, project-local instructions, dependencies and source provenance; include Windows, WSL and other accessible environments.
- Review known indicators against the [LeaderboardCoup incident record](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/leaderboardcoup.md). Inspect files as data without executing them.
- Mark unknown origins, anomalous files and unreviewed changes for investigation. If credible compromise is suspected, suspend affected automation, isolate the host, preserve evidence and follow the incident response guidance.
- Document scope, coverage gaps, findings and unresolved risks. Do not claim an endpoint is clean solely because known indicators were absent.
- Obtain owner approval before altering production or deploying any new security control.

## Proposed intake and approval gates

1. Quarantine candidate artifacts outside live agent skill paths; disable automatic installation or execution of unreviewed instructions.
2. Verify upstream owner and full repository identity; pin an immutable revision. Popularity, names and marketplace audit badges are insufficient.
3. Inspect complete file contents, bundled scripts, instruction hierarchy and dependency manifests/lockfiles. Treat unknown executable dependencies or unexpected initialization steps as review blockers.
4. Conduct static security and dependency checks; record tool versions, findings and coverage gaps.
5. Test explicitly approved candidates in an isolated, disposable environment without production credentials, sensitive mounts or unrestricted network access.
6. Record intended capabilities, allowed filesystem/network access, dependency versions, file hashes, test outcomes, reviewer and approval status.
7. Promote only the reviewed revision into an internal registry; prevent silent updates and require the same review for a new version.
8. Monitor, revoke and roll back affected revisions when new evidence or unexpected changes arise.

## Supplementary review controls

INFERRED — Evaluate [SkillSpector and OpenShell/NemoClaw](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/agent-runtime-security.md) only after the above intake gates. Baseline the approved MCP tool names, definitions, schemas and permissions alongside the pinned code; treat changed definitions as unapproved even if the version string is unchanged. Diff and re-review before enabling them. Avoid sending skill contents or vault data to an unauthorized analyzer. The [roadmap](../ROADMAP.md) sequences this work.

## Proposed registry fields

Skill ID; owner/repository; pinned commit or release and digest; approved file hashes; dependencies; permission manifest; intended agents; test evidence; reviewer; approval/revocation dates; status and rollback reference. Store no credentials or restricted artifacts in Knowledge Core.

## Acceptance gates

- Every enabled skill in the evaluated scope is attributable to an approved revision, with unknown entries reported.
- An unapproved or modified skill cannot execute automatically in the tested environment.
- Restricted filesystem, network and tool actions are denied by independent enforcement; approval requirements cannot be overridden by skill instructions.
- A representative approved skill still functions within its authorized scope.
- Revocation and rollback are demonstrable; results are logged with failures and uncertainty.

INFERRED — [NeMo Guardrails](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nemo-guardrails.md) and [garak](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nvidia-garak.md) may supplement this process but cannot certify software dependencies or serve as the sole security boundary.

## Status

UNVERIFIED — Registry implementation, enforcement integration, workstation audit and acceptance testing are all pending. No automatic installation, permission changes, endpoint scanning or policy activation was performed in this intake.

## Sources

- [LeaderboardCoup incident record](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/leaderboardcoup.md) — primary advisory references and defensive context.
- [Existing information governance](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Business/information-governance.md) and [agent operating rules](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/AGENTS.md) — current vault boundaries.
- Owner-authorized security discussion, 2026-12-22 — proposed process; not an adopted SOP.

- [Original Knowledge Core contribution, 2026-12-22](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/SOPs/agent-skill-supply-chain.md) — migrated without claiming implementation or owner acceptance.
