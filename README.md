# Communications Commons

One [Agent Skill](https://agentskills.io/specification) for neighbors who want to
keep in touch, organize mutual aid and teach each other how their communications work.

## Why Install This Skill

A pantry has two MeshCore users. Someone without a radio needs a written reply.
The volunteer who carries requests leaves early. Who brings the answer back?

Communications Commons helps your agent turn questions like this into a plan
you can print, practice without the agent and improve together.

## Quick Start

Clone this repository as a directory named communications-commons inside your
agent's supported skills directory. Keep the whole directory together.

    git clone https://github.com/magnus919/communications-commons.git communications-commons

Try asking your agent:

> Help us run a 15-minute paper exercise for the pantry. One volunteer leaves
> early. Give each person a separate role card and help us compare the answers.

Or print [The missing reply](assets/missing-reply.md) and start without software.

## What You Get

- [Community mapping](references/community.md) and [four workshops](references/workshops.md) for beginners and facilitators
- [MeshCore onboarding and diagnostics](references/mesh.md) with optional maintainer guides
- [PACE planning](assets/pace-plan-worksheet.md), [check-ins](assets/communications-check-in-card.md) and [after-action reviews](assets/exercise-and-after-action-review.md)
- [Field planning](references/field.md) and [offline helpers](references/helpers.md)

## Triggers

Ask about accessible communications, training a backup, MeshCore delivery,
shared points of failure, outage rehearsals or a neighborhood radio plan.
For immediate emergencies use established local procedures and emergency services.

## Requirements

No catalog installation or service account is needed to use the downloaded skill.
Optional helpers require Python 3.9+. Hardware tests need appropriate equipment,
permission and local operating procedures. Keep private details on your own copies.

## Verification and credits

Run `python3 -B -m unittest discover -s tests` from this directory.
[Evaluation prompts](evals/evals.json) require separate human or agent review.
See [sources and limitations](references/sources.md) for the Anarchist Radio
Relay League publications and the PACE and MeshCore material adapted from
Magnus Hedemark's agent-skills repository. [MIT license](LICENSE.md).

## First rehearsal

Start with a [participation agreement](assets/agreement.md). Give the facilitator
the [worked example](references/pantry.md), print the [role slips](assets/missing-reply.md)
and use an [observer sheet](assets/observer.md) per round. Review [privacy](references/privacy.md)
before sharing any feedback.

## Learn by role

[Choose a path](references/paths.md) for a member, operator, steward, coordinator
or instructor. Start with [radio basics](references/radio-school.md), compare
[network options](references/compare.md) and [power budgets](references/power.md),
or practice a shift at the [message desk](references/desk.md).

## Optional paper exercises

Use the [anonymous pilot form](assets/pilot.md) with a consenting group.
Generate a self-contained, printable packet from the checkout with Python 3.9+
and a fresh output filename.

    python3 scripts/pilot_packet.py > ../pilot.html

Print single-sided and keep facilitator pages private. For shorter drills use
[scenario cards](assets/scenarios.md) with separate [facilitator events](references/scenarios.md).

See [release notes and verification](RELEASE.md) for coverage and limitations.
