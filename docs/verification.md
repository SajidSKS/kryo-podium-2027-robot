# Verification plan

| ID | Check | Evidence to collect | Status |
|---|---|---|---|
| V01 | Rule compliance | Current official rules and Q&A; stowed size, mass, permitted configurations and operation | Open |
| V02 | Packaging | Pass 16 CAD and reported 13-pose clash audit; physical fit, service access and wheel clearance | Digital report included; physical checks open |
| V03 | Mass and CG | Pass 16 calculated 13.557 kg mass and reported CG states; weigh components and complete robot with payload | Digital report included; weighing open |
| V04 | Drivetrain | Motor current, thermal rise, stopping, turn radius, encoder calibration | Open |
| V05 | Electrical integration | Actual driver logic thresholds, power budget, grounding, wiring and protection review | Open |
| V06 | Lift | Representative object dimensions, grip retention, stability and controlled lowering | Open |
| V07 | Cycle | Ball feed success, repeatability, jam detection and recovery | Open |
| V08 | Marksman | Guarded release tests and repeatability under event conditions | Open |
| V09 | PTO selector | Mechanical engagement proof; no shift under load or powered torque; fault behavior | Open |
| V10 | Ascent | Supervised secured ladder fixture, independent load support, progressive load tests, braking/retention | Open |
| V11 | Firmware | Hardware-in-loop tests and operator-stop / communication-loss behavior | Open |
| V12 | Analytical models | Automated numerical and input-validation checks | 6 tests pass locally with Python 3.12 |

A simulated motion or a calculation is not proof of structural integrity, real-time control, rule compliance or competition performance. Record results with configuration, measured inputs, test conditions and reviewer.
