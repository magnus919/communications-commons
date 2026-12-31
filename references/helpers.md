# Offline helpers

From the skill root with Python 3.9 or later. Both print JSON, require no network,
never change equipment and return exit 2 for invalid inputs.

    python3 scripts/audit.py assets/example.json

Use a separate local JSON file per pair, function and direction. P, A, C and E
each take a list of dependency aliases. Missing or empty lists mean unknown.
Use identical labels for the same physical resource across tiers. The script
ignores case and outer whitespace but cannot infer synonyms. The example flags
handset on PA and volunteer on PC, with E unknown. Investigate what disappears
if each fails. A shared label merits review, not automatic rejection.

    python3 scripts/runtime.py --wh 60 --watts 1.5 2.5 --reserve 20

60 usable Wh before holding back 20% leaves 48 Wh. At 4 W average that gives
12 estimated hours. Count losses once at the same measurement boundary.
Use [field planning](field.md) for duty cycles. Don't add mutually exclusive
peak loads as if simultaneous or treat an estimate as a service guarantee.

When asked about a target duration, state the surplus or shortfall in hours.
For a 14-hour target the example falls short by two hours. Ask for a measured
trial under the actual load before depending on it.

## Print a pilot

    python3 scripts/pilot_packet.py > pilot.html

Use a new destination outside the checkout if you want to keep generated files
separate. The command writes self-contained HTML to standard output. Print
single-sided on Letter paper. Confirm one role per page in preview. Keep the
facilitator pages separate. See [pilot instructions](../assets/pilot.md).
