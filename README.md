# PODIUM 2027 | Multi-Discipline Competition Robot

[![Engineering status](https://img.shields.io/badge/status-design%20prototype-orange)](docs/status.md) [![Python](https://img.shields.io/badge/model-Python%203.10%2B-blue)](simulation/) [![Hardware](https://img.shields.io/badge/controller-STM32G474RE-blue)](hardware/)

A student engineering project developing one mobile robot for five disciplines in the ASME Engineering Games PODIUM CY2027 challenge. This repository is a portfolio-oriented design snapshot, not a released robot build or a claim of competition results.

## Design objectives

- Integrate Sprint, Lift, Cycle, Marksman and Ascent into a single compact platform.
- Use a four-wheel, non-omnidirectional drivetrain with aluminium T-slot framing and an aluminium sheet base.
- Separate drive/navigation and mechanism control across two STM32 NUCLEO-G474RE boards.
- Investigate reusing two traction motors to power the ladder-climbing crank via a selectable power take-off (PTO).
- Track mass, packaging, control interfaces and verification rather than treating CAD motion as hardware validation.

## System architecture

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

| Discipline | Current engineering direction | Status |
|---|---|---|
| Sprint | Skid steering, encoders, IMU, forward ToF sensing | Architecture drafted |
| Lift | Fork and retaining keepers for an upright dumbbell; front/rear packaging | Concept, needs measured object and stability tests |
| Cycle | Ball collection, indexing and controlled discharge | Concept, needs feed trials |
| Marksman | Catapult with repeatable release | New design direction, not tuned |
| Ascent | Wheel-powered PTO and crank-driven climbing | Preliminary transmission study, not load-tested |

## Repository contents

| Path | Contents |
|---|---|
| `docs/` | Design decisions, discipline notes, risks, source register and verification plan |
| `hardware/` | Control architecture and preliminary component register |
| `firmware/` | Interface and state-machine requirements; no deployable firmware claimed |
| `simulation/` | Runnable analytical PTO and differential-drive models |
| `tests/` | Automated numerical and input-validation tests |
| `cad/` | CAD integration and export checklist; original CAD not bundled |
| `.github/workflows/` | Test workflow for GitHub Actions |

## Run the engineering models

Python 3.10+; standard library only.

```sh
python -m simulation.pto
python -m simulation.drive
python -m unittest discover -s tests -v
```

The models estimate transmission torque/speed, ideal climb duration, and differential-drive motion under explicit assumptions. They do not model full ladder contact, structural strength, traction, controller timing or electrical protection. Do not use their output alone to size a load-bearing climbing mechanism.

## Current limitations

A historical 27 November integration study reported a parked CAD envelope of 388 × 390 × 387 mm and nominal mass of 16.42 kg against a 15 kg competition limit. That revision used a side mast and is superseded by the requirement for front/rear access without lateral chassis motion. Those dimensions and mass are **not** validation of the revised design. Hardware trials, updated mass/CG estimates and a fresh interference review remain open.

See [engineering status](docs/status.md), [verification plan](docs/verification.md) and [source register](docs/sources.md).

## Contributors and release

This is team-based student engineering work. Add accurate contributor credits and approved source attribution before publication. No open-source license has been selected; rights to team design files and third-party material must be confirmed separately. This project is not an official ASME publication.
