# Keeping a station available

Draw each powered part, including clients, site backhaul, shared charger and
any powered accessibility aid. Mark what fails together. Define a measurement
boundary. A battery rating in amp-hours alone cannot compare unlike voltages.
Nominal watt-hours equal nominal volts times amp-hours. Use measured usable
energy for the actual pack, load and conditions when available.

## Example with one missed charging day

A simulated load spends 90% at 1 W and 10% at 6 W, averaging 1.5 W. Add a
2.5 W client for 4 W. A battery with 80 usable Wh upstream of a measured 75%
conversion stage delivers 60 Wh at the load. Holding back 20% leaves 48 Wh,
or 12 hours. For a 14-hour window the deficit is 8 Wh or two hours.
Run [runtime](helpers.md) with 60 Wh at the load. Do not apply losses again.

If the desk normally operates eight hours each day, a full start followed by
a missed recharge requires 64 Wh over two shifts, assuming zero idle consumption
between shifts. The reserve policy leaves a 16 Wh deficit. Measure standby draw
and charging overhead before deciding how to cover it. A volunteer may agree
to a shorter staffed window only if both ends receive the change.

## Choosing and maintaining equipment

Compare supported packs by measured usable energy, weight, storage conditions,
replacement supply, approved charger, safe operating temperatures and service
life from the specific manuals. Replaceable cells can simplify swaps when the
device permits them. Rechargeable packs require compatible charging capacity.
Neither chemistry nor a matching connector establishes voltage, polarity or
charger compatibility. Record the exact approved combination. Refer distribution,
protection, controller sizing and wiring to a qualified installer.

At a shared desk assign a caretaker, inspection and queue procedure. Use
manufacturer-approved chargers, follow supervision and spacing instructions
and stop use of damaged or overheating equipment. Follow local fire guidance
for an incident. Do not improvise repairs. Record due inspections and recycling
routes. Separate ready and unavailable inventory.

Solar recovery varies with shading, orientation, season and weather. Compare
measured daily Wh delivered at the chosen boundary with consumption, including
a low-output period. A panel's peak watts multiplied by daylight hours is
not evidence. If no measurements exist, show the no-charge case and leave
recovery unknown. See [evidence](ledger.md) and [worksheet](../assets/energy.md).
