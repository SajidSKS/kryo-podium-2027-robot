# Engineering status

See the [17 December snapshot](updates/2026-12-17.md) for current discipline work and verification gaps. The decision log below describes the 28 November baseline; it does not declare a current wiring or CAD release.

## Decision log

| ID | Decision | Classification |
|---|---|---|
| D01 | RadioLink T8FB transmitter with R8EF receiver | User-selected baseline |
| D02 | Two NUCLEO-G474RE controllers; drive/navigation on A, mechanisms on B | User-selected architecture |
| D03 | Four-wheel non-omnidirectional chassis; no lateral chassis translation | Latest user constraint |
| D04 | Aluminium T-slot frame and aluminium sheet base | Latest user direction |
| D05 | Lift and Ascent share a front or rear packaging zone | Latest user direction; exact end and structure unresolved |
| D06 | Marksman uses catapult rather than the old flywheel proposal | Latest user direction; release design unresolved |
| D07 | Reuse two traction motors via PTO for Ascent | Proposed/current design direction; mechanically unverified |
| D08 | CAN plus separate mechanism-enable line | Previous electrical proposal; reconfirm current interfaces |

## Historical versus current

The side-mast FreeCAD revision C reported 388 × 390 × 387 mm parked envelope and 16.42 kg nominal mass. It does not represent the newer Pass 16 rear Lift/Ascent and front Cycle layout. The repository now includes the [Pass 16 assembly](../CAD/PODIUM_Master.FCStd), [engineering report](../Documentation/Final_Engineering_Report.pdf), [validation report](../Documentation/Validation_Report.pdf), [operation guide](../Documentation/Mechanism_Operation_Guide.pdf), and [BOM](../BOM/). The reports give a 381.98 × 368.00 × 388.50 mm starting envelope, 13.557 kg calculated mass and zero clashes in 13 digital poses. Their referenced `Engineering/` validation scripts are not included, so these reported results have not been rerun from source in this repository. They do not establish physical or official-rule compliance.

## Release gates

Before fabrication or competition claims, review the assembly and electrical design, independently check the current official rules and Q&A, and measure mass, stability and load-bearing performance on hardware.
