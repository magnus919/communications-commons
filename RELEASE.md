# Communications Commons · offline skill

December 31, 2026 UTC. Install the complete communications-commons directory
as described in the [README](README.md). The printable exercises are optional.
No external services or hardware are required for the paper exercises.

| Work | Merged revision or delivery | Evidence |
|---|---|---|
| A–F · participation, privacy and written replies | [PR 2](https://github.com/magnus919/communications-commons/pull/2) · 54e5a88 | [Baseline](evidence/baseline.md) and [paired simulations](evidence/prototype.md) |
| G–N · five learning paths, radio, power and desk procedures | [PR 3](https://github.com/magnus919/communications-commons/pull/3) · 13e2edf | [Curriculum walkthroughs](evidence/curriculum.md) |
| O–P · failure scenarios, offline packet and regression checks | [PR 4](https://github.com/magnus919/communications-commons/pull/4) · 708b3a9 | [Candidate review](evidence/candidate.md) |
| R · packaging, verification and recovery | Release PR containing this file | Use the PR's merge commit as the archive source. |

The original human pilot (Q) was removed from scope by the maintainer.
No volunteer trial, radio coverage, installed-host activation or accessibility
outcome is claimed. The synthetic review met 44 of 45 assertions initially.
The paper fallback passed a targeted retest after clarification. See the
[claim ledger](references/ledger.md) for version and jurisdiction limits.

## Reproduce verification

Extract a clean archive into a directory named communications-commons. Run
the [plan checks](IMPLEMENTATION-PLAN.md#verification) and generate the print
packet. Check the pantry exercise twice. Withhold the decision after Maple
accepts locally. The table should still show an unanswered offer. Restore
the slip and return confirmation before recording shared agreement. Neither
record proves pickup.

The candidate archive passed nine automated tests and reference validation.
In a disposable clone, reverting the candidate restored the exact curriculum
tree and its six tests passed. Local recovery took under one second at
whole-second resolution, excluding setup, review and redistribution.
For this documentation-only release the recovery target is 708b3a9.
Use the [recovery procedure](IMPLEMENTATION-PLAN.md#recovery) and keep any
participant records outside the checkout.

## Automated releases

Every pull request and push to main builds a clean ZIP from tracked skill files.
The validation job checks names and bytes before extraction, runs the Agent
Skills reference validator and exercises the unpacked scripts and links.
Only a successful main build can publish. The release job downloads that same
artifact, checks its digest and skips unchanged bytes. New packages get a UTC
date and workflow run number as their tag. A manual run on main repeats the
same checks. Published bytes are downloaded again and compared.

For local reproduction use Python 3.12 with skills-ref==0.1.1 on PATH.
Run `python3 tools/package.py` from the checkout. To verify a downloaded
package against its matching checkout run
`python3 tools/package.py --check /path/to/communications-commons.zip`.
The install ZIP omits development files, test fixtures and GitHub workflows.
Format validation does not exercise account-specific upload or approval.
