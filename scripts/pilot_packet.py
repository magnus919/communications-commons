"""Write a self-contained, large-print HTML paper pilot to standard output."""
from html import escape


def page(kind, title, paragraphs, blanks=()):
    print('<section><header>Communications Commons / ' + escape(kind) + '</header>')
    print('<h1>' + escape(title) + '</h1>')
    for paragraph in paragraphs:
        print('<p>' + escape(paragraph) + '</p>')
    for label in blanks:
        print('<div>' + escape(label) + '</div>')
    print('<footer>Fictional exercise only • Stop at any objection • No transmissions</footer></section>')


def main():
    print("""<!doctype html><html lang="en"><meta charset="utf-8">
<title>Communications Commons | The missing reply</title>
<style>
@page {size:letter; margin:0.7in}
body{margin:auto;max-width:7.1in;font:16pt/1.35 sans-serif;color:#142d37}
section{break-before:page;padding-top:0.12in}
section:first-child{break-before:auto}
header,footer{font-size:13pt;font-weight:bold;color:#145456}
header{border-top:5pt solid;padding-top:10pt}
h1{font-size:26pt;line-height:1.12}
div{padding-bottom:26pt;border-bottom:1pt solid;margin:10pt 0}
footer{margin-top:18pt}
</style><body>""")
    page("Facilitator only", "The missing reply", [
        "Invite four role players and two facilitators. Use blank slips and pens. Print single-sided. Share only the current role pages. The second facilitator leads the replay unaided.",
        "Offer accessible formats, breaks and private withdrawal. Agree who may carry each message and what can be recorded. Confirm consent before each round. No personal details. Stop if anyone objects.",
        "Allow two minutes to agree on note delivery, five to play, three to compare and five to replay. Allow more time for access and feedback. Remove the relay when the table gets the request.",
        "Compare the two written accounts before discussing them. Choose one change together. For round two hold back the decision slip after Maple writes it. Compare, then restore it and compare again.",
        "A local decision can exist while the table still has no answer. An offer alone proves no agreement. Record refusals accurately. No paper result proves radio coverage or actual pickup."])
    for number, total, first in ((1, 6, 4), (2, 8, 5)):
        kind = "Round " + str(number)
        page(kind, "Maple", [
            f"Ask in writing for {total} empty crates to be collected at the east entrance before 4 pm. You cannot go to the table. Choose who may carry your notes.",
            "If an offer arrives, accept, change or decline it in writing. Send that decision back. Record your account independently."],
            ["Request ID and terms", "Written answer received", "My decision", "What the table confirmed", "Still open"])
        page(kind, "Relay", [
            "Use written slips. Confirm permission before delivering them. Keep the request ID and terms intact.",
            "When the table receives the request, leave the exercise. Pass only authorized written notes to the replacement. No verbal briefing."],
            ["ID and request", "Authorized audience", "Last confirmed step", "Next action and return format"])
        page(kind, "Replacement", [
            "Use only the authorized notes. Keep the same request ID. Respect a refusal to involve you. Leave unknowns open.",
            "Carry the written offer to Maple. Pass the decision slip through the facilitator to the table. Carry the table’s confirmation back to Maple."],
            ["ID and last known step", "Offer delivered", "Decision returned", "Confirmation still needed"])
        page(kind, "Distribution table", [
            f"Read back the request in writing. You can collect {first} crates at the east entrance at 3:45 pm and the remaining {total-first} tomorrow. Ask whether that works.",
            "A decision needs to reach you. Return a written confirmation if it does. Keep your own record before comparing."],
            ["Request ID and terms", "My offer", "Decision actually received", "Confirmation sent", "Still open"])
    page("Facilitators only", "Anonymous review", [
        "Keep original notes local. Ask permission before sharing a summary. Record only fictional outcomes. If permission is withheld, do not share.",
        "Check each end for quantity, place, timing, actual decision and unresolved work. Confirm disposal arrangements."],
        ["Version, date, consent and roles", "Round 1 records and first mismatch", "Access feedback and change applied",
         "Round 2 records before and after return", "Independent replay and retest outcome", "Remaining gap, owner and review date",
         "Summary permission and disposal"])
    print("</body></html>")


if __name__ == "__main__":
    main()
