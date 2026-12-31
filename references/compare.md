# Choosing a path when the obvious one fails

Use two scenarios throughout. **Pantry** needs a written decision within five
minutes and loses its shared phone. **Depot** can wait until tomorrow but loses
its internet gateway. These are fictional deadlines. For each option identify
the actual bearer, client, consenting reader and return path. Count service
fees, volunteer time, maintenance and independent power. Verify legality for
the bearer, content and equipment before any live use. Common hardware does
not establish interoperability.

## Shortlist for the pantry and depot

| Candidate and source | Pantry without handset | Depot without internet | Evidence needed and cost |
|---|---|---|---|
| [MeshCore](mesh.md) | A phone-dependent companion loses its user interface. Seek a tested independent client or paper relay. | Check local radio route and listening schedule, including reply. | Two people read back the same ID. Budget site power, clients and loaners. |
| [Meshtastic](https://meshtastic.org/docs/introduction/) | Check actual screen and input support. A second app on the dead phone fails too. | Verify compatible devices, local configuration and both endpoints without cloud services. | Test independently of MeshCore. Include batteries and replacement devices. |
| [Reticulum](https://reticulum.network/manual/whatis.html) with [LXMF](https://github.com/markqvist/LXMF) | A messaging client needs an accessible host and an available interface. Reject a phone-only plan. | Establish which interfaces still connect. If messages queue, agree who checks later. | Confirm destination receipt and reply after delay. Budget host uptime and any relay maintenance. |
| Local Wi-Fi | An independent terminal can use a locally hosted board if the desk can access it. | Test local addressing, authentication and application with WAN unavailable. | A connected icon proves no application access. Budget access point and server power. [Local management example](https://help.ui.com/hc/en-us/articles/28457353760919-UniFi-Local-Management) is vendor-specific. |

If no independent device is available, choose a consented paper exchange for
the pantry. For the depot, prefer an already demonstrated local path with a
scheduled return over an untested gateway. Do not migrate platforms during
the exercise. Repeat with the power supply removed from the diagram.

## Other candidates

For each route below, provide a readable reply to the originator through a
chosen liaison if necessary. Mark the request pending until the answer actually
returns. For delayed traffic include expiry, next collection time and who checks.
The source links establish capabilities, never local availability.

| Candidate | Prerequisite and recurring cost | Failure and return test |
|---|---|---|
| [Winlink](https://winlink.org/) | Eligible operator, configured station, account and chosen email path. Maintain equipment and training. | Gateway down can strand an internet-dependent exchange. Verify the actual mode, recipient inbox and written reply before expiry. |
| [JS8Call](https://js8call.com/) | Compatible stations, computers and scheduled operators. Budget power and operator time. | Propagation or missed schedule delays text. Have the receiving operator return the request ID and decision in an agreed window. |
| [APRS](https://www.aprs.org/) | Messaging-capable endpoints and appropriate authorization. Maintain stations. | A position report proves no readable reply. Avoid exposing locations. Verify a synthetic text return independent of any unavailable gateway. |
| [Packet/BBS](https://ema.arrl.org/wp-content/uploads/2015/06/Getting_Started_with_NTS_Digital.pdf) | Compatible packet clients, mailbox and retrieval agreement. Maintain host and shifts. | Mail can wait unread. Check collection, expiry and return to the original reader. Historic example, verify present service. |
| [AREDN](https://docs.arednmesh.org/en/3.25.5.0/arednHow-toGuides/beginner-guide.html) | Eligible stations, IP path and hosted service. Budget site upkeep. | Reachable node with failed server. Verify app login and an accessible two-way transaction. |
| [Satellite messenger example](https://www.garmin.com/en-US/blog/general/you-asked-we-answered-your-inreach-device-questions/) | Verify plan, coverage, permissions, usable sky view and standalone input. Budget fees. | Obstruction, expired service or companion dependency. Verify ordinary two-way messages, never use distress activation for practice. |
| Existing wired desk link | Working endpoints, responsible site owner, readable terminal or interpreter. Budget repair and power. | Shared switch loses power. Demonstrate a written reply with the real dependency map. |
| Paper | Safe route, consent, accessible copies and volunteer shifts. Budget supplies and travel. | Courier leaves. Confirm handoff, returned decision and final readback. |

Treat undocumented features as questions for the specific release manual.
When a candidate cannot meet the deadline, keep it for a different function
or leave a documented gap. See [ledger](ledger.md).
