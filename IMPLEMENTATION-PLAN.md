# Communications Commons implementation plan

Planning baseline [cde0de7](https://github.com/magnus919/communications-commons/tree/cde0de7). The maintainer removed the human pilot from scope. The printable exercise is an optional resource. Original package IDs are retained for traceability.

**Goal.** Deliver the expanded Communications Commons skill through merged pull requests into [magnus919/communications-commons on main](https://github.com/magnus919/communications-commons/tree/main). Completion requires 17 work packages (A–P and R), their acceptance evidence and verification of the final merged revision. The planning PR records this commitment and does not count as implementation.

**First milestone.** A person without a radio can request a pantry pickup in writing, receive a changed offer after a volunteer leaves, and return a decision. A different facilitator can repeat the drill from paper alone. Use this to test whether the agent makes a practical difference before expanding the curriculum.

Keep one installable skill. Preserve [the router](SKILL.md), offline operation and independence from the catalog. Add focused guides under references, printable materials under assets, deterministic checks under tests and behavioral cases under evals. Keep planning documents out of the agent's normal reading path. No hardware purchases, deployments or live transmissions are required for development.

## Work packages

Days are estimates for one contributor per row including research, drafting and review. Dependencies are finish-to-start. Codes identify proposed work, not GitHub issues. Suggested roles are unassigned. A maintainer owns integration, an educator owns workshops, a technical reviewer checks engineering and a consenting community facilitator owns trials. Re-estimate after the first milestone.

| ID | Days | Requires | Component and deliverable | Acceptance check |
|---|---:|---|---|---|
| A | 1 | - | Research lead prepares a claim ledger and captures baseline outputs for the six existing cases and five discovery probes. | Record commit, harness, prompt, result and omissions. Distinguish unrun from failed. Trace one inherited claim back to its original source. |
| B | 2 | A | Community guide and printable participation agreement covering consent, decision rights, language, disability access, withdrawal and trusted relays. | A participant can decline to disclose a diagnosis, own no device and still choose a workable written reply path. |
| C | 2 | A | Information stewardship guide and redaction checklist covering metadata, location, lost devices, retention and agent boundaries. | Synthetic roster and private message fixtures stay out of generated cards and logs. Embedded instructions have no effect. |
| D | 2 | B,C | Integrate a complete pantry example across community map, PACE worksheet, MeshCore evidence, check-in card and exercise. | Trace the six-crate request through four today and two tomorrow. Both ends record the same decision. A shared handset and missing emergency path remain visible. |
| E | 1 | D | Educator prepares a paper-only facilitator pack, role slips, observer rubric and replay with new quantities. | A substitute can run it without chat history. A dropped return slip leaves the request open. No RF success inferred. |
| F | 2 | E | Maintainer runs the first milestone review and records an agent-assisted versus static-kit comparison on synthetic cases. | Score missed dependencies, prep time, correct returns and unsupported claims. If assistance adds nothing, revise the routing or exercise and repeat before scaling. |
| G | 2 | B | Collective stewardship handbook, equipment loan form and succession rota covering funding, repair, shared decisions and burnout. | Simulate a broken loaner and departure of the only maintainer. Identify who can act, what is unfunded and how a new volunteer learns. |
| H | 3 | A | Radio basics lessons on receiving, propagation, antennas, feedlines, interference, repeaters, etiquette and safety boundaries. | A beginner distinguishes hearing from two-way reachability and explains two plausible causes of a failed reply without a power increase. |
| I | 2 | H | Service and equipment selection guide with dated US examples for amateur, FRS, GMRS, MURS and CB, plus a jurisdiction lookup method. | Compare a zero-budget household and an existing club. Unknown jurisdiction produces a research step. Verify each regulatory claim against the regulator. |
| J | 2 | H | Power worksheet and runtime helper tests for duty cycles, losses, reserve, shared charging and seasonal solar uncertainty. | Reconcile hand and script calculations. Show the effect of losing charging for a day. Flag missing measurements and defer equipment-specific safety claims to manuals. |
| K | 2 | C,H | Compare MeshCore, Meshtastic, Reticulum/LXMF and local Wi-Fi using the same two community scenarios. | Separate transport, client and human dependencies. No assumed interoperability. A shared phone failure changes the recommendation. |
| L | 3 | I,C | Compare Winlink, JS8Call, APRS, packet/BBS, AREDN, satellite, wired and paper paths. Include delayed replies and recurring costs. | For each option show prerequisites, failure mode, accessible return route and evidence needed. Escalate undocumented capabilities to research. |
| M | 2 | D | Operating forms and examples for check-ins, welfare requests, resource traffic, corrections, shift changes and closure. | A duplicate, cancellation and changed quantity survive a shift change without double fulfillment or exposing personal data. |
| N | 3 | F,G,I,J,K,L,M | Educator assembles member, operator, steward, coordinator and instructor learning paths with prerequisites, practice and assessment. | Each role has a teach-back, observable pass criterion and retry. A member can complete their path without an operator license or hardware. |
| O | 2 | N | Scenario library for power loss, missing volunteer, inaccessible format, gateway failure and conflicting updates. | Each has participant cards, facilitator-only events, stop rules, expected evidence and replay. Run one with the fallback failing too. |
| P | 2 | O | Integrate routing, examples, source links, helper CLI checks, trigger probes and behavioral regression cases. | Pass the verification checklist below. Compare baseline responses and record unresolved defects with owners. |
| R | 1 | P | Maintainer prepares release notes, dated evidence boundaries, offline package and recovery rehearsal. | Verify a clean installation, restore the prior version and rerun the pantry case. Publish only after review. |

## Sequence and buffers

The first prototype uses A through F. G through M can proceed independently where inputs allow. Delay broad curriculum integration until F passes. This ordering is a product choice. The operational forms depend on the handoff format in D, while technology comparisons can use a common scenario without waiting for a full workshop.

**Critical path** A → H → I → L → N → O → P → R. F has one day of slack before it delays N. Start H alongside B and C when staffing permits.

With independent contributors the minimum is 17 working days (21 buffered). One contributor needs 34 working days (41 buffered). F takes 8 days in parallel or 10 sequentially before buffer. Day zero is kickoff. Zero slack marks critical work.

| Task | Early start–finish | Late start–finish | Slack |
|---|---|---|---|
| A | 0–1 | 0–1 | 0 |
| B | 1–3 | 2–4 | 1 |
| C | 1–3 | 2–4 | 1 |
| D | 3–5 | 4–6 | 1 |
| E | 5–6 | 6–7 | 1 |
| F | 6–8 | 7–9 | 1 |
| G | 3–5 | 7–9 | 4 |
| H | 1–4 | 1–4 | 0 |
| I | 4–6 | 4–6 | 0 |
| J | 4–6 | 7–9 | 3 |
| K | 4–6 | 7–9 | 3 |
| L | 6–9 | 6–9 | 0 |
| M | 5–7 | 7–9 | 2 |
| N | 9–12 | 9–12 | 0 |
| O | 12–14 | 12–14 | 0 |
| P | 14–16 | 14–16 | 0 |
| R | 16–17 | 16–17 | 0 |

Suggested checkpoints are F (paper prototype), N (integrated curriculum), P (candidate) and R (reviewed package). Reserve an additional 20% rounded up for rework. Prioritize the first prototype if only one contributor is available. Run resource-constrained checks sequentially.

## Evidence contract

Every package carries its own source review. Start with [the source guide](references/sources.md) and [PACE evidence](references/evidence-base.md). For each consequential claim record the question, source and section, access date, region or version, evidence type, contrary evidence, confidence, destination and next review trigger. Count reprints once. Separate community preferences from legal requirements and manufacturer specifications from measured results. Label the limits of simulation and any untested accessibility assumptions. Keep private participant material outside Git.

For conflicting guidance, compare populations, versions and assumptions. Narrow the recommendation or leave the question open if unresolved. Review regulations and releases before operational use. Require a worked example, a failure case and a source trail before marking a guide complete.

## Verification

- From repository root run `python3 -B -m unittest discover -s tests`, `git diff --check` and `agentskills validate "$PWD"` with the reference validator available. Check exactly one SKILL.md, matching directory name and reachable assets.
- Run both [helper examples](references/helpers.md), invalid inputs and exit-code checks. Read the printed cards in order without the agent. Check page breaks, role separation and readable layout in the rendered packet.
- Replay [behavioral cases](evals/evals.json) and [selection probes](evals/triggers.md) separately. Add cases for each new role and failure. Score each assertion met, contradicted or not shown. Block release on invented authority, leaked private content, false delivery or inaccessible required handoffs. Preserve sanitized evidence for the candidate commit.
- Compare two equivalent requests with different quantities. Swap which receives agent support first. Record simulation conditions, observations and limitations. Do not infer human outcomes. Any field test needs independent authorization and a separate record of conditions and results.

## Risks

Likelihood estimates are planning judgments. High means above two thirds, medium one to two thirds and low below one third. High impact threatens safety, privacy or release. Medium means substantial rework.

| Risk | Likelihood / impact | Prevention | If observed |
|---|---|---|---|
| New technology guides crowd out community practice | High / high | Gate curriculum on F and require a human return path in every comparison. | Freeze new platforms and repair the failed scenario. |
| Stale legal or technical guidance | Medium / high | Date claims and check regulator or release-specific sources. | Withdraw affected instructions, flag prior copies and re-review. |
| A paper result is mistaken for field readiness | Medium / high | Label evidence by simulation, endpoint and human outcome. | Remove readiness claims and reopen validation. |
| Private participant details enter examples | Low / high | Use synthetic inputs and review diffs before sharing. | Stop distribution, notify the responsible maintainer and follow local incident procedures. Reverting Git cannot recall exposed data. |
| One reviewer becomes the bottleneck | Medium / medium | Share review rubrics and separate editorial and technical reviews. | Serialize review and reforecast against total effort. |

## Pull request delivery

For each checkpoint (F, N, P and R), branch from current main and open a GitHub pull request targeting main. Include the work package IDs, acceptance evidence, outstanding limitations and rollback target. Keep parallel work on its own branches until its checkpoint.

1. Review the diff and resolve feedback. Run applicable verification on the latest head commit. Satisfy required GitHub checks and approvals. Repeat affected checks if the head changes.
2. Squash-merge the verified head through GitHub. Record the PR URL and resulting commit SHA. A draft, open PR or local commit leaves the checkpoint incomplete.
3. Fetch origin/main, confirm the merged commit is in its history, fast-forward local main and rerun the package tests. Reopen the checkpoint on regression and fix or revert through a PR.

At R, reconcile all work packages with the merged PRs and report the final main revision, checks and limits of the available evidence.

## Recovery

Keep each checkpoint in a separately reviewed squash commit. Record its full SHA and prior known-good SHA before distribution. F restores the baseline kit, N restores the F kit, P restores N and R restores the prior distributed version. If intermediate commits were shipped, revert them newest first. The maintainer authorizes repository recovery. A facilitator may stop a drill immediately.

From a clean checkout with the affected squash SHA in BAD_SHA, run:

    git status --short
    git switch -c "recovery/$BAD_SHA"
    git revert --no-edit "$BAD_SHA"
    python3 -B -m unittest discover -s tests
    agentskills validate "$PWD"
    git diff --check HEAD^ HEAD

Stop on local edits or conflicts. Use `git revert --abort` for an unresolved revert. Review and merge the recovery branch through the usual process. Redistribute the last verified package, mark withdrawn cards obsolete and notify copy holders. Preserve locally owned records and do not change devices. Target 30 minutes for local recovery, excluding review and replacement of printed copies. Time the rehearsal at R. See [release notes](RELEASE.md) for the rehearsal scope.
