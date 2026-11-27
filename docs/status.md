# Engineering status — 2026-11-27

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

The side-mast FreeCAD revision C reported 388 × 390 × 387 mm parked envelope and 16.42 kg nominal mass. It does not represent the latest front/rear-only direction. Do not reuse its interference, mass or motion claims for the new layout without rerunning them. The two-wheel PTO study is a separate proposal, not a verified assembly in that historical model.

## Release gates

No fabrication release until the revised assembly, electrical design, rule interpretation, mass budget, stability analysis and load-bearing tests are reviewed. Do not publish the team's unpublished competition details or original files without permission.
