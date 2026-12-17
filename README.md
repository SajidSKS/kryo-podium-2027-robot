# PODIUM 2027 | Multi-Discipline Competition Robot

[![Engineering status](https://img.shields.io/badge/status-design%20prototype-orange)](docs/status.md) [![Python](https://img.shields.io/badge/model-Python%203.10%2B-blue)](simulation/) [![Hardware](https://img.shields.io/badge/controller-STM32G474RE-blue)](hardware/)

A student engineering project developing one mobile robot for five disciplines in the ASME Engineering Games PODIUM CY2027 challenge. Pass 16 is the historical integrated CAD package. Later discipline work is tracked separately in the [17 December engineering snapshot](docs/updates/2026-12-17.md); it is not a new integrated release. It is not a released robot build or a claim of competition results.

## Design objectives

- Integrate Sprint, Lift, Cycle, Marksman and Ascent into a single compact platform.
- Use a four-wheel, non-omnidirectional drivetrain with aluminium T-slot framing and an aluminium sheet base.
- Use two STM32 NUCLEO-G474RE boards to provide sufficient pins and interfaces. The final I/O split must be reconciled with the wiring and firmware.
- Investigate reusing two traction motors to power the ladder-climbing crank via a selectable power take-off (PTO).
- Track mass, packaging, control interfaces and verification rather than treating CAD motion as hardware validation.

## Pass 16 architecture (historical)

```mermaid
flowchart LR
  RC[RadioLink T8FB / R8EF] --> A[Controller A: drive and coordination]
  S[Encoders / IMU / ToF] --> A
  A --> D[Four traction motor channels]
  A <-->|Proposed wired CAN| B[Controller B: mechanisms]
  A -->|Proposed enable interlock| B
  B --> L[Lift]
  B --> C[Cycle]
  B --> M[Marksman catapult concept]
  B --> P[Ascent PTO selector / interlocks]
  D -.->|Two selected motor outputs| P
  P --> K[Climbing crank]
```

| Discipline | Pass 16 engineering direction | Status at Pass 16 |
|---|---|---|
| Sprint | Skid steering, encoders, IMU, forward ToF sensing | Architecture drafted |
| Lift | Rear three-stage mast with fork and retaining keepers | CAD and calculations; needs measured object and stability tests |
| Cycle | Permanent front intake and open-exit shooter | CAD and calculations; needs feed trials |
| Marksman | Unloaded-start spring catapult | CAD and trajectory calculations; needs physical tuning |
| Ascent | Wheel-powered PTO and alternating-hook climbing | CAD and calculations; not load-tested |

## Repository contents

| Path | Contents |
|---|---|
| `docs/` | Design decisions, discipline notes, risks, source register and verification plan |
| `hardware/` | Control architecture and preliminary component register |
| `firmware/` | Interface and state-machine requirements; no deployable firmware claimed |
| `simulation/` | Runnable analytical PTO and differential-drive models |
| `tests/` | Automated numerical and input-validation tests |
| `CAD/` | Pass 16 FreeCAD master and subassemblies, STEP, STL and DXF exports, component library |
| `BOM/` | Parts, procurement and cutting lists |
| `Documentation/` | Engineering, validation and operation reports; hardware verification checklist |
| `cad/` | Earlier PTO model and macro; see its README for revision scope |

See the [December engineering review](docs/december-design-review.md) for the latest layout and mechanism work.

## Run the engineering models

Python 3.10+; standard library only.

```sh
python -m simulation.pto
python -m simulation.drive
python -m unittest discover -s tests -v
```

The models estimate transmission torque/speed, ideal climb duration, and differential-drive motion under explicit assumptions. They do not model full ladder contact, structural strength, traction, controller timing or electrical protection. Do not use their output alone to size a load-bearing climbing mechanism.

## Current limitations

A historical 27 November side-mast study reported a parked envelope of 388 × 390 × 387 mm and nominal mass of 16.42 kg. The newer Pass 16 report estimates a 381.98 × 368.00 × 388.50 mm starting envelope and 13.557 kg mass, and reports zero clashes across 13 simulated poses. These are digital design results from the [engineering report](Documentation/Final_Engineering_Report.pdf) and [validation report](Documentation/Validation_Report.pdf), not measured hardware results or independent confirmation of rule compliance. The report references validation scripts that are not included here. Physical mass, stability, mechanism performance, safety and current official rules still need verification. See the [known limitations](Documentation/Known_Limitations.md).

See [engineering status](docs/status.md), [verification plan](docs/verification.md) and [source register](docs/sources.md).

## Contributors and release

This is team-based student engineering work. Add accurate contributor credits and approved source attribution before publication. No open-source license has been selected; rights to team design files and third-party material must be confirmed separately. This project is not an official ASME publication.
