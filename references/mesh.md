# MeshCore for a mutual-aid group

Ask which person is waiting for an answer. For device troubleshooting establish device role, firmware build,
board revision, client and transport. Work from redacted observations. Leave
private provisioning to the device owner through a trusted local process.

## First session

Pair a beginner with a willing peer. Use [getting started](getting-started.md)
for the role and board. Do not flash an already working device as a first step.
Ask the beginner to find power, client connection and the group-approved destination.
Have them explain what a missing reply would mean and point to the agreed fallback.
With permission, exchange a fictional request and a changed quantity in reply.
Have the beginner initiate the return exchange independently. Record whether
each human can read, interpret and respond, including with their accessibility aids.

## The message didn't get there

| Last evidence | Next question |
|---|---|
| App accepted input | Did the companion accept it? Check [host interface](companion-and-host-interfaces.md). |
| A node appeared | An advert can travel one way. Check [network operations](network-operations.md) separately at each end. |
| A relay observed a packet | Which endpoint, if any, confirmed it? Check [routing and ACK semantics](packet-format-and-routing.md) for the actual mode. |
| Endpoint confirmed | Did the intended human see it? Ask for a readback through an agreed path. |
| A person replied | Did the response reach the requester? Who took responsibility and what remains open? |

Avoid repeated sends when the disposition is unclear. Use the agreed move-on
trigger. If a phone hosts both the mesh client and an alternate chat app,
test loss of the phone on paper before assuming independence.

## For maintainers only

Consult only the matching stack. Treat release inventories as historical.
Read the installed settings before discussing changes. Keep observations local
and minimal. Skip capture and publishing unless explicitly scoped and authorized.

- Stock builds: [release history](release-history.md), [inventory](firmware-release-index.md), [audit](firmware-source-audit.md), [sensors](sensor-node-development.md).
- Cascade: [install](cascade-installation.md), [operate](cascade-operations.md), [scope](cascade-incoming-scope-policy.md), [updates](cascade-updates.md), [change record](../assets/cascade-repeater-change-record.md), [versions](cascade-release-inventory.md), [sources](cascade-source-and-releases.md).
- openHop: [install](openhop-installation.md), [modem](openhop-modem-firmware.md), [operate](openhop-operations.md), [diagnose](openhop-troubleshooting.md), [record](../assets/openhop-repeater-change-record.md), [sources](openhop-source-and-releases.md).
- Observers: [capture](capture-workflow.md), [configuration](configuration.md), [deployment](deployment-and-troubleshooting.md), [publisher sources](source-index.md). For CoreScope see [deploy](corescope-deployment.md), [monitor](corescope-monitoring.md), [recover](corescope-operations.md), [sources](corescope-sources.md).
