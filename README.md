# Communications Commons

One [Agent Skill](https://agentskills.io/specification) for neighbors who want to
keep in touch, organize mutual aid and teach each other how their communications work.

[![Download Communications Commons ZIP](https://img.shields.io/badge/Download_skill-ZIP-087F67?style=for-the-badge&logo=github)](https://github.com/magnus919/communications-commons/releases/latest/download/communications-commons.zip)

## Install in ChatGPT

1. **[Download communications-commons.zip](https://github.com/magnus919/communications-commons/releases/latest/download/communications-commons.zip)** and keep it zipped. If your browser unpacks it automatically, use **Save Link As**.
2. In the ChatGPT sidebar, open **Plugins → Skills**.
3. Select **Add → Upload from your computer** and choose the ZIP. Wait for the scan and review any prompts.
4. Check **Skills → Installed**, then start a chat and try the [example below](#quick-start).

Missing **Skills** or **Upload**? [OpenAI documents access](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) for eligible Business, Enterprise, Healthcare and Edu accounts. Your workspace administrator can restrict uploads. You can also [print the exercise](assets/missing-reply.md) without ChatGPT.

## Other platforms

**[Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** — Keep the ZIP intact. Open **Plugins → Add → Upload plugin**. On the older layout use **Customize → Skills → + → Create skill → Upload a skill**. Check that Skills and code execution are enabled.

**Coding assistants** — Extract the ZIP once. Copy the whole `communications-commons` folder into one project directory below. Create the parent directories if needed. Start a new session in that project.

| Platform | Where the file should end up, relative to your project |
|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/communications-commons/SKILL.md` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/communications-commons/SKILL.md` |
| [GitHub Copilot and VS Code](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) | `.github/skills/communications-commons/SKILL.md` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.gemini/skills/communications-commons/SKILL.md` |
| [Cursor](https://cursor.com/docs/context/skills) | `.cursor/skills/communications-commons/SKILL.md` |

**Updates** — Use the same button for the latest version. Replace your previous copy and avoid nested folders. For older versions, choose **communications-commons.zip** under [Releases](https://github.com/magnus919/communications-commons/releases). GitHub’s **Source code** archives contain the development repository.

## Why Install This Skill

A pantry has two MeshCore users. Someone without a radio needs a written reply.
The volunteer who carries requests leaves early. Who brings the answer back?

Communications Commons helps your agent turn questions like this into a plan
you can print, practice without the agent and improve together.

## Quick Start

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
